#!/usr/bin/env python3
"""Deterministic static security & hardening auditor for CI/Docker files."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

SKIP_DIRS = {
    ".git",
    ".hg",
    ".svn",
    "node_modules",
    "target",
    "dist",
    "build",
    ".next",
    ".svelte-kit",
    ".pocket-studio",
    "__pycache__",
    ".venv",
    "venv",
    "vendor",
}

USES_RE = re.compile(r"^\s*-?\s*uses:\s*([^\s#]+)")
SHA40_RE = re.compile(r"@[0-9a-f]{40}$")
FROM_RE = re.compile(r"^\s*FROM\s+(?:--\S+\s+)*([^\s#]+)", re.IGNORECASE)
PERMS_WRITE_ALL_RE = re.compile(r"^permissions\s*:\s*write-all\b", re.IGNORECASE)
USER_RE = re.compile(r"^\s*USER\s+([^\s#]+)", re.IGNORECASE)
SECRET_ENV_RE = re.compile(
    r"^\s*(?:ARG|ENV)\s+[A-Z0-9_]*(?:SECRET|TOKEN|PASSWORD|PASSWD|API_KEY|PRIVATE_KEY|ACCESS_KEY)\b",
    re.IGNORECASE,
)
UNTRUSTED_EVENT_RE = re.compile(
    r"\$\{\{\s*github\.event\.(?:issue|pull_request|comment|discussion|review|pages|commits|head_commit|workflow_run)\.[^}]*\}\}"
)
SEVERITY_ORDER = {"low": 1, "medium": 2, "high": 3, "critical": 4}


def rel_posix(path: Path, root: Path) -> str:
    """Return POSIX relative path string."""
    return path.relative_to(root).as_posix()


def finding(file_path: str, line: int, severity: str, rule: str, message: str, fix: str) -> dict[str, object]:
    """Build structured finding dict."""
    return {
        "file": file_path,
        "line": line,
        "severity": severity,
        "rule": rule,
        "message": message,
        "remediation": fix,
    }


def audit_dockerignore(di: Path, root: Path) -> list[dict[str, object]]:
    """Verify .dockerignore exists and excludes sensitive local artifacts."""
    rel = rel_posix(di, root)
    if not di.is_file():
        return [
            finding(
                rel,
                1,
                "medium",
                "missing-dockerignore",
                "Dockerfile present without .dockerignore; build context may leak .env, .git, or local artifacts",
                "Create .dockerignore excluding .env, .env.*, .git, uploads/, artifacts/, tmp/, and node_modules/",
            )
        ]
    lines = {ln.strip().rstrip("/") for ln in di.read_text(encoding="utf-8", errors="ignore").splitlines()}
    missing = [tok for tok in (".env", ".git") if tok not in lines and f"{tok}*" not in lines]
    if missing:
        return [
            finding(
                rel,
                1,
                "low",
                "dockerignore-incomplete",
                f"{rel} missing recommended exclusions: {', '.join(missing)}",
                "Add .env, .env.*, and .git entries to .dockerignore",
            )
        ]
    return []


def audit_dockerfile(path: Path, root: Path, has_dockerignore: bool) -> list[dict[str, object]]:
    """Inspect Dockerfile for :latest tags, ARG/ENV secrets, COPY . risk, and final non-root USER."""
    issues: list[dict[str, object]] = []
    rel = rel_posix(path, root)
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    stage_idx = 0
    stage_users: dict[int, str] = {}
    stage_start_line: dict[int, int] = {0: 1}

    for lineno, raw in enumerate(lines, start=1):
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        from_m = FROM_RE.match(raw)
        if from_m:
            stage_idx += 1
            stage_start_line[stage_idx] = lineno
            image = from_m.group(1)
            if image.endswith(":latest") or (":" not in image and "@sha256:" not in image and image.lower() != "scratch"):
                issues.append(
                    finding(
                        rel,
                        lineno,
                        "low",
                        "unpinned-base-image",
                        f"Base image '{image}' uses :latest or unpinned tag",
                        "Pin base image to an explicit minor version or immutable @sha256 digest",
                    )
                )
            continue
        if SECRET_ENV_RE.match(raw):
            issues.append(
                finding(
                    rel,
                    lineno,
                    "high",
                    "dockerfile-secret-arg-env",
                    "Secret-like variable declared via Dockerfile ARG/ENV persists in image layers/history",
                    "Pass build secrets via RUN --mount=type=secret and inject runtime secrets via orchestrator env",
                )
            )
        if not has_dockerignore and re.match(r"^\s*(?:COPY|ADD)\s+\.\s", raw, re.IGNORECASE):
            issues.append(
                finding(
                    rel,
                    lineno,
                    "medium",
                    "copy-all-without-dockerignore",
                    "COPY/ADD '.' runs without a .dockerignore in repo root",
                    "Add .dockerignore excluding .env*, .git, and build artifacts",
                )
            )
        user_m = USER_RE.match(raw)
        if user_m:
            stage_users[stage_idx] = user_m.group(1)

    if stage_idx > 0:
        final_user = stage_users.get(stage_idx)
        if final_user is None or final_user in {"root", "0", "0:0"}:
            issues.append(
                finding(
                    rel,
                    stage_start_line.get(stage_idx, 1),
                    "high",
                    "container-runs-as-root",
                    "Final container stage lacks a non-root USER directive",
                    "Add an explicit non-root USER (e.g., USER 10001:10001 or non-root appuser) in the runtime stage",
                )
            )
    return issues


def audit_workflow(path: Path, root: Path) -> list[dict[str, object]]:
    """Inspect GitHub Actions workflow for SHA pinning, permissions, concurrency, and run: injection."""
    issues: list[dict[str, object]] = []
    rel = rel_posix(path, root)
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    has_permissions = any(re.match(r"^permissions\s*:", ln) for ln in lines)
    has_concurrency = any(re.match(r"^concurrency\s*:", ln) for ln in lines)
    in_run_block = False
    run_indent = 0

    if not has_permissions:
        issues.append(
            finding(
                rel,
                1,
                "medium",
                "ci-missing-permissions",
                "Workflow lacks top-level least-privilege 'permissions:' block",
                "Declare explicit 'permissions: contents: read' at workflow root",
            )
        )
    if not has_concurrency:
        issues.append(
            finding(
                rel,
                1,
                "low",
                "ci-missing-concurrency",
                "Workflow lacks 'concurrency:' group cancellation for stale push/PR runs",
                "Add 'concurrency: { group: ..., cancel-in-progress: true }'",
            )
        )

    for lineno, raw in enumerate(lines, start=1):
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        if in_run_block and indent <= run_indent:
            in_run_block = False

        if re.search(r"\bpull_request_target\b", raw):
            issues.append(
                finding(
                    rel,
                    lineno,
                    "high",
                    "ci-pull-request-target",
                    "Uses pull_request_target trigger (verify no untrusted PR head code is checked out or executed)",
                    "Switch to pull_request or strictly isolate privileged steps from untrusted PR code",
                )
            )

        if PERMS_WRITE_ALL_RE.match(raw):
            issues.append(
                finding(
                    rel,
                    lineno,
                    "high",
                    "ci-excessive-permissions",
                    "Workflow sets 'permissions: write-all', granting overly broad GITHUB_TOKEN scopes",
                    "Replace write-all with minimal explicit permissions (e.g., contents: read)",
                )
            )

        uses_m = USES_RE.match(raw)
        if uses_m:
            target = uses_m.group(1).strip("\"'")
            if not target.startswith(("./", "docker://")) and not SHA40_RE.search(target):
                issues.append(
                    finding(
                        rel,
                        lineno,
                        "medium",
                        "ci-unpinned-action",
                        f"Third-party GitHub Action '{target}' is not pinned to a 40-char commit SHA",
                        "Pin to a 40-char commit SHA with an inline version comment (e.g., @<sha> # vX.Y.Z)",
                    )
                )

        run_m = re.match(r"^(\s*(?:-\s*)?)run:\s*(.*)$", raw)
        if run_m:
            rest = run_m.group(2).strip()
            if rest.startswith(("|", ">")):
                in_run_block = True
                run_indent = indent
            elif UNTRUSTED_EVENT_RE.search(rest):
                issues.append(
                    finding(
                        rel,
                        lineno,
                        "high",
                        "ci-script-injection",
                        "Untrusted github.event.* expression interpolated directly inside run: shell line",
                        "Bind expression in env: and reference \"$VAR\" safely in shell",
                    )
                )
            continue

        if in_run_block and UNTRUSTED_EVENT_RE.search(raw):
            issues.append(
                finding(
                    rel,
                    lineno,
                    "high",
                    "ci-script-injection",
                    "Untrusted github.event.* expression interpolated directly inside multi-line run: block",
                    "Bind expression in env: and reference \"$VAR\" safely in shell",
                )
            )
    return issues


def find_infra_files(root: Path) -> tuple[list[Path], list[Path]]:
    """Locate Dockerfiles and GitHub workflow files cleanly within bounded depth."""
    dockerfiles: list[Path] = []
    workflows: list[Path] = []
    root_depth = len(root.parts)
    for dirpath, dirnames, filenames in os.walk(root):
        current = Path(dirpath)
        depth = len(current.parts) - root_depth
        dirnames[:] = [d for d in sorted(dirnames) if (d not in SKIP_DIRS or d == ".github") and depth < 4]
        for fname in sorted(filenames):
            if fname == "Dockerfile" or fname.startswith("Dockerfile."):
                dockerfiles.append(current / fname)
    wf_dir = root / ".github/workflows"
    if wf_dir.is_dir():
        workflows.extend(sorted(p for p in wf_dir.iterdir() if p.is_file() and p.suffix in {".yml", ".yaml"}))
    return dockerfiles, workflows


def audit_repo(root: Path) -> dict[str, object]:
    """Run deterministic CI and Dockerfile hardening checks across root."""
    dockerfiles, workflows = find_infra_files(root)
    findings: list[dict[str, object]] = []
    seen_dockerignores: set[Path] = set()
    for df in dockerfiles:
        sibling_di = df.parent / ".dockerignore"
        root_di = root / ".dockerignore"
        target_di = sibling_di if sibling_di.is_file() else root_di
        has_di = target_di.is_file()
        if target_di not in seen_dockerignores:
            seen_dockerignores.add(target_di)
            findings.extend(audit_dockerignore(target_di, root))
        findings.extend(audit_dockerfile(df, root, has_di))
    for wf in workflows:
        findings.extend(audit_workflow(wf, root))

    summary = {"critical": 0, "high": 0, "medium": 0, "low": 0}
    for item in findings:
        sev = str(item["severity"])
        summary[sev] = summary.get(sev, 0) + 1
    return {
        "root": str(root.resolve()),
        "files_scanned": [rel_posix(p, root) for p in [*dockerfiles, *workflows]],
        "summary": summary,
        "findings": findings,
    }


def main() -> int:
    args = sys.argv[1:]
    fail_on = ""
    target_arg = "."
    idx = 0
    while idx < len(args):
        if args[idx] == "--fail-on" and idx + 1 < len(args):
            fail_on = args[idx + 1].lower()
            idx += 2
        else:
            target_arg = args[idx]
            idx += 1

    root = Path(target_arg)
    if not root.exists():
        print(json.dumps({"error": f"Path does not exist: {root}"}))
        return 1
    report = audit_repo(root)
    print(json.dumps(report, indent=2))
    threshold = SEVERITY_ORDER.get(fail_on, 99)
    if any(SEVERITY_ORDER.get(str(f["severity"]), 0) >= threshold for f in report["findings"]):  # type: ignore[index]
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
