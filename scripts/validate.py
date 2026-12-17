#!/usr/bin/env python3
"""Validate Pocket Studio skills, relative links, evals, and helper scripts."""

from __future__ import annotations

import json
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REL_LINK_RE = re.compile(r"\[[^\]]+\]\((\./[^)#]+|\.\./[^)#]+)")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def check_links(md_path: Path, errors: list[str]) -> None:
    """Verify every relative markdown link resolves cleanly."""
    text = md_path.read_text(encoding="utf-8")
    for rel in REL_LINK_RE.findall(text):
        if not (md_path.parent / rel).resolve().exists():
            errors.append(f"{md_path.relative_to(ROOT)}: broken relative link -> {rel}")


def validate_skills(errors: list[str]) -> int:
    """Validate all SKILL.md files and evals/evals.json suites."""
    skill_files = sorted((ROOT / "skills").rglob("SKILL.md"))
    if not skill_files:
        errors.append("No SKILL.md files found under skills/")
        return 0

    for sf in skill_files:
        text = sf.read_text(encoding="utf-8")
        lines = text.splitlines()
        rel_path = sf.relative_to(ROOT)

        if len(lines) >= 350:
            errors.append(f"{rel_path}: {len(lines)} lines exceeds <350 line limit")
        if not text.startswith("---\n"):
            errors.append(f"{rel_path}: missing YAML frontmatter start")
            continue
        parts = text.split("---\n", 2)
        if len(parts) < 3:
            errors.append(f"{rel_path}: unterminated YAML frontmatter")
            continue

        fm = parts[1]
        name_m = re.search(r"^name:\s*(.+)$", fm, re.M)
        desc_m = re.search(r"^description:\s*(.+)$", fm, re.M)
        lic_m = re.search(r"^license:\s*(.+)$", fm, re.M)
        if not name_m or not desc_m or not lic_m:
            errors.append(f"{rel_path}: frontmatter must define name, description, and license")
            continue

        name = name_m.group(1).strip().strip('"').strip("'")
        desc = desc_m.group(1).strip().strip('"').strip("'")
        if name != sf.parent.name:
            errors.append(f"{rel_path}: name '{name}' != directory '{sf.parent.name}'")
        if not NAME_RE.fullmatch(name) or len(name) > 64:
            errors.append(f"{rel_path}: invalid skill name '{name}'")
        if not desc or len(desc) > 1024:
            errors.append(f"{rel_path}: description length {len(desc)} out of bounds (1..1024)")

        check_links(sf, errors)

        eval_path = sf.parent / "evals/evals.json"
        if not eval_path.is_file():
            errors.append(f"{rel_path}: missing evals/evals.json")
            continue
        try:
            ev = json.loads(eval_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{eval_path.relative_to(ROOT)}: invalid JSON ({exc})")
            continue

        if ev.get("skill_name") != name:
            errors.append(f"{eval_path.relative_to(ROOT)}: skill_name '{ev.get('skill_name')}' != '{name}'")
        cases = ev.get("evals", [])
        pos = sum(1 for c in cases if c.get("should_trigger") is True)
        neg = sum(1 for c in cases if c.get("should_trigger") is False)
        if len(cases) < 5 or pos < 3 or neg < 2:
            errors.append(f"{eval_path.relative_to(ROOT)}: need >=5 cases (>=3 positive, >=2 negative)")
        for idx, case in enumerate(cases, start=1):
            for key in ("id", "prompt", "expected_output"):
                if not case.get(key):
                    errors.append(f"{eval_path.relative_to(ROOT)}: case #{idx} missing '{key}'")

    return len(skill_files)


def validate_scripts(errors: list[str]) -> None:
    """Run deterministic regression tests for bundled helper scripts."""
    detect = ROOT / "skills/workflows/sdlc-workflow/scripts/detect_stack.py"
    qa_discover = ROOT / "skills/roles/qa-engineer/scripts/discover_test_cmd.py"

    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)

        mono = t / "mono"
        (mono / "apps/web").mkdir(parents=True)
        (mono / "apps/web/svelte.config.js").write_text("export default {};", encoding="utf-8")
        (mono / "apps/web/components.json").write_text("{}", encoding="utf-8")
        (mono / "services/api").mkdir(parents=True)
        (mono / "services/api/nest-cli.json").write_text("{}", encoding="utf-8")
        (mono / "services/api/drizzle.config.ts").write_text("export default {};", encoding="utf-8")
        res_mono = json.loads(subprocess.check_output(["python3", str(detect), str(mono)], text=True))
        if res_mono.get("local_adapters") != []:
            errors.append(f"detect_stack monorepo expected empty local_adapters, got {res_mono}")
        if res_mono.get("upstream_pointers", {}).get("shadcn") != "huntabyte/shadcn-svelte@shadcn-svelte":
            errors.append(f"detect_stack monorepo failed shadcn-svelte resolution: {res_mono}")

        go_trap = t / "go-trap"
        go_trap.mkdir()
        (go_trap / "go.mod").write_text("module example.com/api\n", encoding="utf-8")
        (go_trap / "node_modules/pkg").mkdir(parents=True)
        (go_trap / "node_modules/pkg/fake.templ").write_text("<div hx-get='/x'></div>", encoding="utf-8")
        res_trap = json.loads(subprocess.check_output(["python3", str(detect), str(go_trap)], text=True))
        if res_trap.get("local_adapters") != []:
            errors.append(f"detect_stack node_modules trap leaked: {res_trap}")

        go_hm = t / "go-hm"
        go_hm.mkdir()
        (go_hm / "go.mod").write_text("module example.com/web\nrequire github.com/a-h/templ v0.3.0\n", encoding="utf-8")
        (go_hm / "view.templ").write_text("<div data-signals='{count:0}'></div>", encoding="utf-8")
        res_hm = json.loads(subprocess.check_output(["python3", str(detect), str(go_hm)], text=True))
        if res_hm.get("local_adapters") != ["skills/stacks/go-hypermedia"]:
            errors.append(f"detect_stack go-hypermedia failed: {res_hm}")
        res_qa_go = json.loads(subprocess.check_output(["python3", str(qa_discover), str(go_hm)], text=True))
        if [c["command"] for c in res_qa_go.get("commands", [])] != ["templ generate", "go test ./...", "go vet ./..."]:
            errors.append(f"discover_test_cmd Go failed: {res_qa_go}")

        node_repo = t / "node-repo"
        node_repo.mkdir()
        (node_repo / "pnpm-lock.yaml").write_text("lockfileVersion: '9.0'\n", encoding="utf-8")
        (node_repo / "package.json").write_text(
            json.dumps({"scripts": {"test": "vitest run", "lint": "eslint .", "typecheck": "tsc --noEmit"}}),
            encoding="utf-8",
        )
        res_qa_node = json.loads(subprocess.check_output(["python3", str(qa_discover), str(node_repo)], text=True))
        if [c["command"] for c in res_qa_node.get("commands", [])] != ["pnpm test", "pnpm lint", "pnpm typecheck"]:
            errors.append(f"discover_test_cmd pnpm failed: {res_qa_node}")

        empty_dir = t / "empty-dir"
        empty_dir.mkdir()
        (empty_dir / "README.md").write_text("# New Project\n", encoding="utf-8")
        res_empty = json.loads(subprocess.check_output(["python3", str(detect), str(empty_dir)], text=True))
        if res_empty.get("project_state") != "empty":
            errors.append(f"detect_stack empty project_state failed: {res_empty}")

        if res_hm.get("project_state") != "scaffolded":
            errors.append(f"detect_stack scaffolded project_state failed: {res_hm}")

        brown = t / "brownfield"
        (brown / "tests").mkdir(parents=True)
        (brown / "main.py").write_text("print('hi')\n", encoding="utf-8")
        (brown / "tests/test_main.py").write_text("def test_ok(): pass\n", encoding="utf-8")
        res_brown = json.loads(subprocess.check_output(["python3", str(detect), str(brown)], text=True))
        if res_brown.get("project_state") != "brownfield":
            errors.append(f"detect_stack brownfield project_state failed: {res_brown}")


def main() -> int:
    errors: list[str] = []
    skill_count = validate_skills(errors)

    for md in [ROOT / "README.md", ROOT / "ARCHITECTURE.md", *sorted((ROOT / "skills").glob("**/references/*.md"))]:
        if md.is_file():
            check_links(md, errors)

    validate_scripts(errors)

    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f" - {err}")
        return 1

    print(f"VALIDATION PASSED: {skill_count} skills, all links, evals, and helper scripts OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
