#!/usr/bin/env python3
"""Validate Pocket Studio skills, relative links, evals, and helper scripts."""

from __future__ import annotations

import json
import re
import subprocess
import tempfile
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover - PyYAML missing
    yaml = None

ROOT = Path(__file__).resolve().parent.parent
REL_LINK_RE = re.compile(r"\[[^\]]+\]\((\./[^)#]+|\.\./[^)#]+)")
EXPECTED_VERSION = "1.5.0"
BROKEN_INSTALLED_REFS = (
    "skills/stacks/go-hypermedia",
    "sdlc-workflow/references/",
    "devops-engineer/references/",
)


NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def check_links(md_path: Path, errors: list[str], check_portable_refs: bool = False) -> None:
    """Verify every relative markdown link resolves cleanly and check installed-skill portability."""
    text = md_path.read_text(encoding="utf-8")
    for rel in REL_LINK_RE.findall(text):
        if not (md_path.parent / rel).resolve().exists():
            errors.append(f"{md_path.relative_to(ROOT)}: broken relative link -> {rel}")
    if check_portable_refs:
        for bad in BROKEN_INSTALLED_REFS:
            if bad in text:
                errors.append(f"{md_path.relative_to(ROOT)}: hardcoded monorepo cross-skill path '{bad}'")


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
        ver_m = re.search(r"^\s+version:\s*(.+)$", fm, re.M)
        if not name_m or not desc_m or not lic_m or not ver_m:
            errors.append(f"{rel_path}: frontmatter must define name, description, license, and metadata.version")
            continue

        ver = ver_m.group(1).strip().strip('"').strip("'")
        if ver != EXPECTED_VERSION:
            errors.append(f"{rel_path}: metadata.version '{ver}' != '{EXPECTED_VERSION}'")

        name = name_m.group(1).strip().strip('"').strip("'")
        desc = desc_m.group(1).strip().strip('"').strip("'")
        if name != sf.parent.name:
            errors.append(f"{rel_path}: name '{name}' != directory '{sf.parent.name}'")
        if not NAME_RE.fullmatch(name) or len(name) > 64:
            errors.append(f"{rel_path}: invalid skill name '{name}'")
        if not desc or len(desc) > 1024:
            errors.append(f"{rel_path}: description length {len(desc)} out of bounds (1..1024)")

        if yaml is not None:
            try:
                parsed = yaml.safe_load(fm)
            except yaml.YAMLError as exc:
                errors.append(f"{rel_path}: frontmatter is not valid YAML: {str(exc).splitlines()[0]}")
                parsed = None
            if parsed is not None and not isinstance(parsed, dict):
                errors.append(f"{rel_path}: frontmatter must parse to a YAML mapping")

        check_links(sf, errors, check_portable_refs=True)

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
        seen_ids: set[object] = set()
        for idx, case in enumerate(cases, start=1):
            for key in ("id", "prompt", "expected_output"):
                if not case.get(key):
                    errors.append(f"{eval_path.relative_to(ROOT)}: case #{idx} missing '{key}'")
            if not isinstance(case.get("should_trigger"), bool):
                errors.append(f"{eval_path.relative_to(ROOT)}: case #{idx} must define boolean 'should_trigger'")
            cid = case.get("id")
            if cid in seen_ids:
                errors.append(f"{eval_path.relative_to(ROOT)}: duplicate case id '{cid}'")
            seen_ids.add(cid)
            assertions = case.get("assertions")
            if (
                not isinstance(assertions, list)
                or len(assertions) < 2
                or not all(isinstance(a, str) and a.strip() for a in assertions)
            ):
                errors.append(f"{eval_path.relative_to(ROOT)}: case #{idx} must define >=2 non-empty string assertions")

    return len(skill_files)


def validate_scripts(errors: list[str]) -> None:
    """Run deterministic regression tests for bundled helper scripts."""
    detect = ROOT / "skills/workflows/sdlc-workflow/scripts/detect_stack.py"
    qa_discover = ROOT / "skills/roles/qa-engineer/scripts/discover_test_cmd.py"
    audit_infra = ROOT / "skills/roles/devops-engineer/scripts/audit_infra.py"
    run_evals = ROOT / "scripts/run_evals.py"

    for asset_name in ("plan-template.md", "handoff-template.md"):
        if not (ROOT / "skills/workflows/sdlc-workflow/assets" / asset_name).is_file():
            errors.append(f"Missing skills/workflows/sdlc-workflow/assets/{asset_name}")
    if len(run_evals.read_text(encoding="utf-8").splitlines()) > 200:
        errors.append("scripts/run_evals.py exceeded 200-line ceiling")

    res_evals = json.loads(subprocess.check_output(["python3", str(run_evals), "--dry-run", "--json"], text=True))
    if len(res_evals.get("skills", [])) != 13:
        errors.append(f"run_evals.py --dry-run expected 13 skills, got {res_evals}")

    eval_unit = (
        "import importlib.util; s=importlib.util.spec_from_file_location('re','scripts/run_evals.py'); "
        "m=importlib.util.module_from_spec(s); s.loader.exec_module(m); "
        "assert m.strip_reasoning('x\\n</think>\\nbackend-engineer')=='backend-engineer'; "
        "assert m.extract_message_text({'content': None, 'reasoning_content': '<think>a</think>ok'})=='ok'; "
        "assert m.parse_json_object('<think>{bad}</think>\\n```json\\n{\"results\":[{\"pass\":true}]}\\n```')=={'results':[{'pass':True}]}; "
        "assert m.parse_trigger_name('<think>think</think>\\nSkill: `backend-engineer`', {'backend-engineer'})=='backend-engineer'; "
        "ok=False\n"
        "try:\n m.chat('ftp://127.0.0.1','k','m','s','p')\nexcept ValueError:\n ok=True\nassert ok"
    )
    subprocess.check_call(["python3", "-c", eval_unit], cwd=str(ROOT))

    res_self_infra = json.loads(subprocess.check_output(["python3", str(audit_infra), str(ROOT)], text=True))
    if res_self_infra.get("findings") != []:
        errors.append(f"audit_infra.py flagged repo itself: {res_self_infra}")

    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)

        mono = t / "mono"
        (mono / "apps/web").mkdir(parents=True)
        (mono / "apps/web/svelte.config.js").write_text("export default {};", encoding="utf-8")
        (mono / "apps/web/components.json").write_text("{}", encoding="utf-8")
        (mono / "apps/web/bun.lock").write_text("", encoding="utf-8")
        (mono / "apps/web/package.json").write_text(
            json.dumps({"scripts": {"test": "vitest run", "typecheck": "svelte-check"}}),
            encoding="utf-8",
        )
        (mono / "services/api").mkdir(parents=True)
        (mono / "services/api/nest-cli.json").write_text("{}", encoding="utf-8")
        (mono / "services/api/drizzle.config.ts").write_text(
            'export default { dialect: "postgresql" };', encoding="utf-8"
        )
        (mono / "services/py").mkdir(parents=True)
        (mono / "services/py/uv.lock").write_text("version = 1\n", encoding="utf-8")
        (mono / "services/py/pyproject.toml").write_text("[tool.ruff]\nline-length = 100\n", encoding="utf-8")
        res_mono = json.loads(subprocess.check_output(["python3", str(detect), str(mono)], text=True))
        if res_mono.get("local_adapters") != []:
            errors.append(f"detect_stack monorepo expected empty local_adapters, got {res_mono}")
        if res_mono.get("upstream_pointers", {}).get("shadcn") != "huntabyte/shadcn-svelte@shadcn-svelte":
            errors.append(f"detect_stack monorepo failed shadcn-svelte resolution: {res_mono}")
        if "postgresql" not in res_mono.get("detected", []):
            errors.append(f"detect_stack monorepo missed explicit postgresql dialect: {res_mono}")
        res_qa_mono = json.loads(subprocess.check_output(["python3", str(qa_discover), str(mono)], text=True))
        mono_cmds = [(c.get("cwd"), c.get("command")) for c in res_qa_mono.get("commands", [])]
        if ("apps/web", "bun run test") not in mono_cmds or ("services/py", "uv run ruff check .") not in mono_cmds:
            errors.append(f"discover_test_cmd monorepo bun/uv failed: {res_qa_mono}")

        sqlite_repo = t / "sqlite-repo"
        sqlite_repo.mkdir()
        (sqlite_repo / "drizzle.config.ts").write_text('export default { dialect: "sqlite" };', encoding="utf-8")
        (sqlite_repo / "migrations").mkdir()
        (sqlite_repo / "migrations/001.sql").write_text("CREATE TABLE items(id INTEGER PRIMARY KEY);", encoding="utf-8")
        res_sqlite = json.loads(subprocess.check_output(["python3", str(detect), str(sqlite_repo)], text=True))
        if "postgresql" in res_sqlite.get("detected", []) or "sqlite" not in res_sqlite.get("detected", []):
            errors.append(f"detect_stack misclassified sqlite repo: {res_sqlite}")

        raw_sql_repo = t / "raw-sql"
        raw_sql_repo.mkdir()
        (raw_sql_repo / "schema.sql").write_text("CREATE TABLE docs(id INT);", encoding="utf-8")
        res_sql = json.loads(subprocess.check_output(["python3", str(detect), str(raw_sql_repo)], text=True))
        if "postgresql" in res_sql.get("detected", []) or "sql" not in res_sql.get("detected", []):
            errors.append(f"detect_stack generic .sql fallback failed: {res_sql}")

        orm_dep_repo = t / "orm-dep"
        orm_dep_repo.mkdir()
        (orm_dep_repo / "package.json").write_text(
            json.dumps({"dependencies": {"drizzle-orm": "^0.39.0"}}),
            encoding="utf-8",
        )
        res_orm_dep = json.loads(subprocess.check_output(["python3", str(detect), str(orm_dep_repo)], text=True))
        if "postgresql" in res_orm_dep.get("detected", []) or "sql" not in res_orm_dep.get("detected", []):
            errors.append(f"detect_stack drizzle-orm without config misclassified dialect: {res_orm_dep}")

        go_trap = t / "go-trap"
        go_trap.mkdir()
        (go_trap / "go.mod").write_text("module example.com/api\n", encoding="utf-8")
        (go_trap / "node_modules/pkg").mkdir(parents=True)
        (go_trap / "node_modules/pkg/fake.templ").write_text("<div hx-get='/x'></div>", encoding="utf-8")
        res_trap = json.loads(subprocess.check_output(["python3", str(detect), str(go_trap)], text=True))
        if res_trap.get("local_adapters") != []:
            errors.append(f"detect_stack node_modules trap leaked: {res_trap}")
        res_qa_trap = json.loads(subprocess.check_output(["python3", str(qa_discover), str(go_trap)], text=True))
        if "templ generate" in [c["command"] for c in res_qa_trap.get("commands", [])]:
            errors.append(f"discover_test_cmd node_modules templ trap leaked: {res_qa_trap}")

        go_hm = t / "go-hm"
        go_hm.mkdir()
        (go_hm / "go.mod").write_text("module example.com/web\nrequire github.com/a-h/templ v0.3.0\n", encoding="utf-8")
        (go_hm / "view.templ").write_text("<div data-signals='{count:0}'></div>", encoding="utf-8")
        res_hm = json.loads(subprocess.check_output(["python3", str(detect), str(go_hm)], text=True))
        if res_hm.get("local_adapters") != ["go-hypermedia"]:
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
        res_node_detect = json.loads(subprocess.check_output(["python3", str(detect), str(node_repo)], text=True))
        if res_node_detect.get("package_manager") != "pnpm":
            errors.append(f"detect_stack package_manager failed: {res_node_detect}")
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
        (brown / ".github/workflows").mkdir(parents=True)
        (brown / ".github/workflows/ci.yaml").write_text("on: push\n", encoding="utf-8")
        (brown / "main.py").write_text("print('hi')\n", encoding="utf-8")
        (brown / "test_main.py").write_text("def test_ok(): pass\n", encoding="utf-8")
        res_brown = json.loads(subprocess.check_output(["python3", str(detect), str(brown)], text=True))
        if res_brown.get("project_state") != "brownfield" or not {"tests", "ci/docker"}.issubset(
            set(res_brown.get("existing_artifacts", []))
        ):
            errors.append(f"detect_stack brownfield test_*.py/*.yaml detection failed: {res_brown}")

        bad_infra = t / "bad-infra"
        (bad_infra / ".github/workflows").mkdir(parents=True)
        (bad_infra / "Dockerfile").write_text(
            "FROM node:latest\nARG API_SECRET=123\nCOPY . .\n",
            encoding="utf-8",
        )
        (bad_infra / ".github/workflows/ci.yml").write_text(
            "on: [pull_request_target]\njobs:\n  b:\n    runs-on: ubuntu-latest\n    steps:\n"
            "      - uses: actions/checkout@v4\n"
            "      - run: echo ${{ github.event.pull_request.title }}\n",
            encoding="utf-8",
        )
        res_bad_infra = json.loads(subprocess.check_output(["python3", str(audit_infra), str(bad_infra)], text=True))
        rules_hit = {f["rule"] for f in res_bad_infra.get("findings", [])}
        expected_rules = {
            "missing-dockerignore",
            "unpinned-base-image",
            "dockerfile-secret-arg-env",
            "copy-all-without-dockerignore",
            "container-runs-as-root",
            "ci-missing-permissions",
            "ci-missing-concurrency",
            "ci-pull-request-target",
            "ci-unpinned-action",
            "ci-script-injection",
        }
        if not expected_rules.issubset(rules_hit):
            errors.append(f"audit_infra.py missed rules {sorted(expected_rules - rules_hit)}: {res_bad_infra}")

        good_multi = t / "good-multi"
        (good_multi / "apps/api").mkdir(parents=True)
        (good_multi / ".github/workflows").mkdir(parents=True)
        (good_multi / "apps/api/.dockerignore").write_text(".env\n.git\n", encoding="utf-8")
        (good_multi / "apps/api/Dockerfile").write_text(
            "FROM --platform=$BUILDPLATFORM golang:1.24-alpine AS builder\n"
            "FROM gcr.io/distroless/static-debian12:nonroot\nUSER 65532:65532\n",
            encoding="utf-8",
        )
        (good_multi / ".github/workflows/ok.yml").write_text(
            "permissions:\n  contents: read\nconcurrency:\n  group: g\njobs:\n  t:\n    runs-on: ubuntu-latest\n    steps:\n"
            "      - uses: \"actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803\"\n",
            encoding="utf-8",
        )
        res_good = json.loads(subprocess.check_output(["python3", str(audit_infra), str(good_multi)], text=True))
        if res_good.get("findings") != []:
            errors.append(f"audit_infra.py false positive on valid multi-arch/quoted-SHA repo: {res_good}")

        write_all_ci = t / "write-all"
        (write_all_ci / ".github/workflows").mkdir(parents=True)
        (write_all_ci / ".github/workflows/ci.yml").write_text(
            "permissions: write-all\nconcurrency:\n  group: g\njobs: {}\n",
            encoding="utf-8",
        )
        res_wa = json.loads(subprocess.check_output(["python3", str(audit_infra), str(write_all_ci)], text=True))
        if "ci-excessive-permissions" not in {f["rule"] for f in res_wa.get("findings", [])}:
            errors.append(f"audit_infra.py missed permissions: write-all: {res_wa}")


def main() -> int:
    errors: list[str] = []
    skill_count = validate_skills(errors)

    for md in [ROOT / "README.md", ROOT / "ARCHITECTURE.md"]:
        if md.is_file():
            check_links(md, errors, check_portable_refs=False)
    for md in sorted((ROOT / "skills").glob("**/references/*.md")):
        if md.is_file():
            check_links(md, errors, check_portable_refs=True)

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
