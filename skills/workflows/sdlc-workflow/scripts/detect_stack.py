#!/usr/bin/env python3
"""Lightweight repository stack detector for Pocket Studio workflows."""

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

DRIZZLE_DIALECT_RE = re.compile(
    r"""dialect\s*:\s*["'](postgresql|sqlite|turso|mysql|singlestore)["']""", re.IGNORECASE
)
DRIZZLE_DRIVER_RE = re.compile(
    r"""driver\s*:\s*["'](pg|postgres|better-sqlite|libsql|turso|d1-http|mysql2)["']""", re.IGNORECASE
)
PRISMA_PROVIDER_RE = re.compile(
    r"""provider\s*=\s*["'](postgresql|postgres|cockroachdb|sqlite|mysql)["']""", re.IGNORECASE
)
SQLC_ENGINE_RE = re.compile(r"""engine\s*:\s*["']?(postgresql|postgres|sqlite|mysql)["']?""", re.IGNORECASE)

SOURCE_SUFFIXES = (
    ".go",
    ".templ",
    ".ts",
    ".tsx",
    ".js",
    ".jsx",
    ".svelte",
    ".rs",
    ".py",
    ".sql",
    ".tf",
    ".tofu",
    ".html",
    ".css",
)

TEST_SUFFIXES = (
    "_test.go",
    ".test.ts",
    ".test.tsx",
    ".test.js",
    ".test.jsx",
    ".spec.ts",
    ".spec.tsx",
    ".spec.js",
    ".spec.jsx",
    "_test.py",
)


def read_text(path: Path, max_bytes: int = 200_000) -> str:
    """Read a text file safely up to max_bytes."""
    try:
        return path.read_text(encoding="utf-8", errors="ignore")[:max_bytes]
    except OSError:
        return ""


def iter_bounded_files(root: Path, suffixes: tuple[str, ...], max_files: int = 40, max_depth: int = 4) -> list[Path]:
    """Walk repo safely while skipping vendor/build directories."""
    matches: list[Path] = []
    root_depth = len(root.parts)
    for dirpath, dirnames, filenames in os.walk(root):
        current = Path(dirpath)
        depth = len(current.parts) - root_depth
        dirnames[:] = [d for d in sorted(dirnames) if d not in SKIP_DIRS and depth < max_depth]
        for fname in sorted(filenames):
            if fname.endswith(suffixes):
                matches.append(current / fname)
                if len(matches) >= max_files:
                    return matches
    return matches


def has_test_files(root: Path, max_depth: int = 4) -> bool:
    """Check for common test file naming conventions, including pytest test_*.py."""
    root_depth = len(root.parts)
    for dirpath, dirnames, filenames in os.walk(root):
        current = Path(dirpath)
        depth = len(current.parts) - root_depth
        dirnames[:] = [d for d in sorted(dirnames) if d not in SKIP_DIRS and depth < max_depth]
        for fname in filenames:
            if fname.endswith(TEST_SUFFIXES) or (fname.startswith("test_") and fname.endswith(".py")):
                return True
    return False


def candidate_roots(root: Path) -> list[Path]:
    """Return root plus shallow monorepo package roots."""
    roots = [root]
    try:
        children = sorted(root.iterdir())
    except OSError:
        return roots

    for child in children:
        if child.is_dir() and child.name not in SKIP_DIRS:
            if child.name in {"apps", "packages", "services"}:
                try:
                    subchildren = sorted(child.iterdir())
                except OSError:
                    continue
                roots.extend(p for p in subchildren if p.is_dir() and p.name not in SKIP_DIRS)
            elif any((child / m).is_file() for m in ("package.json", "go.mod", "Cargo.toml", "pyproject.toml")):
                roots.append(child)
    return roots[:20]


def normalize_db_dialect(raw: str) -> str:
    """Normalize config dialect/provider tokens to canonical DB markers."""
    val = raw.lower()
    if val in {"postgresql", "postgres", "pg", "cockroachdb"}:
        return "postgresql"
    if val in {"sqlite", "turso", "better-sqlite", "libsql", "d1-http"}:
        return "sqlite"
    if val in {"mysql", "mysql2", "singlestore"}:
        return "mysql"
    return "sql"


def detect_orm_dialect(pkg_dir: Path) -> set[str]:
    """Inspect Drizzle and Prisma config files for their actual SQL dialect."""
    markers: set[str] = set()
    for cfg in ("drizzle.config.ts", "drizzle.config.js", "drizzle.config.mjs", "drizzle.config.cjs"):
        path = pkg_dir / cfg
        if path.is_file():
            snippet = read_text(path, 32_000)
            match = DRIZZLE_DIALECT_RE.search(snippet) or DRIZZLE_DRIVER_RE.search(snippet)
            markers.add(normalize_db_dialect(match.group(1)) if match else "sql")

    prisma_schema = pkg_dir / "prisma/schema.prisma"
    if prisma_schema.is_file():
        match = PRISMA_PROVIDER_RE.search(read_text(prisma_schema, 32_000))
        markers.add(normalize_db_dialect(match.group(1)) if match else "sql")

    return markers


def detect_package_json(pkg_dir: Path) -> tuple[set[str], dict[str, object]]:
    """Extract major JS/TS ecosystem markers from package.json and config files."""
    markers: set[str] = set()
    pkg_data: dict[str, object] = {}
    deps: dict[str, str] = {}
    pkg_path = pkg_dir / "package.json"
    if pkg_path.is_file():
        try:
            loaded = json.loads(read_text(pkg_path))
            if isinstance(loaded, dict):
                pkg_data = loaded
        except json.JSONDecodeError:
            pkg_data = {}

        for key in ("dependencies", "devDependencies", "peerDependencies"):
            section = pkg_data.get(key)
            if isinstance(section, dict):
                deps.update(section)

        checks = {
            "svelte": ("svelte", "@sveltejs/kit"),
            "nextjs": ("next",),
            "react": ("react", "react-dom"),
            "nestjs": ("@nestjs/core",),
            "nodejs-backend": ("express", "fastify", "hono", "@hono/node-server"),
            "tailwind": ("tailwindcss", "@tailwindcss/vite", "@tailwindcss/postcss"),
            "typescript": ("typescript",),
            "postgresql": ("pg", "postgres", "@neondatabase/serverless", "@vercel/postgres", "@electric-sql/pglite"),
            "sqlite": ("better-sqlite3", "@libsql/client", "sqlite3"),
            "mysql": ("mysql2",),
            "htmx": ("htmx.org",),
            "alpine": ("alpinejs", "@alpinejs/csp"),
            "datastar": ("@starfederation/datastar",),
        }
        for label, packages in checks.items():
            if any(pkg in deps for pkg in packages):
                markers.add(label)

    orm_markers = detect_orm_dialect(pkg_dir)
    if orm_markers:
        markers |= orm_markers
    elif any(pkg in deps for pkg in ("drizzle-orm", "prisma", "@prisma/client")) and not (
        markers & {"postgresql", "sqlite", "mysql"}
    ):
        markers.add("sql")

    if (pkg_dir / "components.json").is_file():
        markers.add("shadcn")
    if (pkg_dir / "tsconfig.json").is_file():
        markers.add("typescript")
    if (pkg_dir / "nest-cli.json").is_file():
        markers.add("nestjs")
    if any((pkg_dir / f).is_file() for f in ("svelte.config.js", "svelte.config.ts")):
        markers.add("svelte")
    if any((pkg_dir / f).is_file() for f in ("next.config.js", "next.config.mjs", "next.config.ts")):
        markers.add("nextjs")
    return markers, pkg_data


def detect_go(go_dir: Path) -> set[str]:
    """Detect Go, SQL engine, and hypermedia companions scoped to go_dir."""
    go_mod = go_dir / "go.mod"
    if not go_mod.is_file():
        return set()
    content = read_text(go_mod).lower()
    markers = {"go"}
    templ_files = iter_bounded_files(go_dir, (".templ",), max_files=25)
    html_files = iter_bounded_files(go_dir, (".html",), max_files=25)
    if "templ" in content or templ_files:
        markers.add("templ")
    if "datastar" in content:
        markers.add("datastar")
    if any(tok in content for tok in ("pgx", "lib/pq", "postgres")):
        markers.add("postgresql")
    if any(tok in content for tok in ("go-sqlite3", "modernc.org/sqlite")):
        markers.add("sqlite")
    if "go-sql-driver/mysql" in content:
        markers.add("mysql")

    for sqlc_name in ("sqlc.yaml", "sqlc.yml"):
        sqlc_path = go_dir / sqlc_name
        if sqlc_path.is_file():
            match = SQLC_ENGINE_RE.search(read_text(sqlc_path, 32_000))
            markers.add(normalize_db_dialect(match.group(1)) if match else "sql")

    for path in templ_files + html_files:
        snippet = read_text(path, 32_000).lower()
        if "hx-" in snippet or "htmx" in snippet:
            markers.add("htmx")
        if "x-data" in snippet or "alpine" in snippet:
            markers.add("alpine")
        if "data-signals" in snippet or "data-bind" in snippet or "datastar" in snippet:
            markers.add("datastar")
    return markers


def detect_python(py_dir: Path) -> set[str]:
    """Detect Python, FastAPI, and explicit SQL drivers."""
    markers: set[str] = set()
    pyproject = py_dir / "pyproject.toml"
    reqs = py_dir / "requirements.txt"
    if pyproject.is_file() or reqs.is_file() or (py_dir / "pytest.ini").is_file():
        markers.add("python")
        content = (read_text(pyproject, 64_000) + "\n" + read_text(reqs, 64_000)).lower()
        if "fastapi" in content:
            markers.add("fastapi")
        if any(tok in content for tok in ("psycopg", "asyncpg", "postgres")):
            markers.add("postgresql")
        elif any(tok in content for tok in ("aiosqlite", "sqlite")):
            markers.add("sqlite")
        elif any(tok in content for tok in ("pymysql", "aiomysql", "mysqlclient")):
            markers.add("mysql")
        elif any(tok in content for tok in ("sqlalchemy", "alembic", "sqlmodel")):
            markers.add("sql")
    return markers


def detect_js_package_manager(root: Path, root_pkg: dict[str, object]) -> str | None:
    """Detect root JS package manager from lockfiles or packageManager field."""
    if (root / "pnpm-lock.yaml").is_file():
        return "pnpm"
    if (root / "bun.lock").is_file() or (root / "bun.lockb").is_file():
        return "bun"
    if (root / "yarn.lock").is_file():
        return "yarn"
    if (root / "package-lock.json").is_file():
        return "npm"
    pkg_mgr = root_pkg.get("packageManager")
    if isinstance(pkg_mgr, str):
        for name in ("pnpm", "bun", "yarn", "npm"):
            if pkg_mgr.startswith(f"{name}@"):
                return name
    return None


def inspect_project_state(root: Path, candidates: list[Path], detected: set[str]) -> dict[str, object]:
    """Classify repo lifecycle state (empty, scaffolded, brownfield) and existing artifacts."""
    manifests_present = bool(detected) or any(
        (c / m).is_file()
        for c in candidates
        for m in ("package.json", "go.mod", "Cargo.toml", "pyproject.toml", "requirements.txt", "Dockerfile")
    )

    source_files = iter_bounded_files(root, SOURCE_SUFFIXES, max_files=25, max_depth=4)
    source_count = len(source_files)

    artifacts: list[str] = []
    if (root / ".pocket-studio/brief.md").is_file():
        artifacts.append(".pocket-studio/brief.md")
    if (root / ".pocket-studio/plan.md").is_file():
        artifacts.append(".pocket-studio/plan.md")
    if any((root / d).is_dir() and any((root / d).glob("*.md")) for d in ("docs/specs", "docs/adr")):
        artifacts.append("docs/specs-or-adr")
    if (root / "README.md").is_file():
        artifacts.append("README.md")

    has_migrations = (root / "migrations").is_dir() or bool(iter_bounded_files(root, (".sql",), max_files=3, max_depth=3))
    if has_migrations:
        artifacts.append("sql/migrations")

    has_tests = (root / "tests").is_dir() or has_test_files(root)
    if has_tests:
        artifacts.append("tests")

    wf_dir = root / ".github/workflows"
    has_workflows = wf_dir.is_dir() and (any(wf_dir.glob("*.yml")) or any(wf_dir.glob("*.yaml")))
    has_ci_or_docker = (
        any((root / f).is_file() for f in ("Dockerfile", "compose.yml", "compose.yaml", "docker-compose.yml", "docker-compose.yaml"))
        or has_workflows
    )
    if has_ci_or_docker:
        artifacts.append("ci/docker")

    if source_count == 0 and not manifests_present and not has_tests and not has_migrations:
        state = "empty"
        entry = "Empty dir: use devops-engineer directly for single-tool setup (Tier 0), or start product-manager -> software-architect (+ product-designer) -> devops/dev -> parallel QA/Security/Code Review."
    elif source_count >= 4 or (source_count >= 1 and (has_tests or has_migrations or "docs/specs-or-adr" in artifacts)):
        state = "brownfield"
        entry = "Brownfield repo: inspect existing code/tests/git hotspots first; route isolated fixes straight to 1 owning role (Tier 0), or run PM delta brief + touched Architect/Designer checks (Tier 1)."
    else:
        state = "scaffolded"
        entry = "Scaffolded skeleton: run Stage Catch-Up (product-manager -> software-architect + product-designer) before ambiguous multi-file builds; allow crystal-clear Tier 0 tasks directly."

    return {
        "project_state": state,
        "source_file_count_capped": source_count,
        "existing_artifacts": artifacts,
        "recommended_entry": entry,
    }


def detect_repo(root: Path) -> dict[str, object]:
    """Detect stacks, project lifecycle state, and map local adapters vs. dynamic pointers."""
    detected: set[str] = set()
    root_pkg: dict[str, object] = {}
    candidates = candidate_roots(root)
    for candidate in candidates:
        pkg_markers, pkg_data = detect_package_json(candidate)
        if candidate == root and pkg_data:
            root_pkg = pkg_data
        detected |= pkg_markers
        detected |= detect_go(candidate)
        detected |= detect_python(candidate)
        if (candidate / "Cargo.toml").is_file():
            detected.add("rust")

    if any(
        (root / f).is_file()
        for f in ("Dockerfile", "compose.yml", "compose.yaml", "docker-compose.yml", "docker-compose.yaml")
    ):
        detected.add("docker")
    if iter_bounded_files(root, (".sql",), max_files=5) and not (detected & {"postgresql", "sqlite", "mysql"}):
        detected.add("sql")
    if iter_bounded_files(root, (".tf", ".tofu"), max_files=5):
        detected.add("terraform")
    if any((root / f).is_file() for f in ("Chart.yaml", "kustomization.yaml", "kustomization.yml")) or any(
        (root / d).is_dir() for d in ("k8s", "kubernetes")
    ):
        detected.add("kubernetes")

    if detected & {"postgresql", "sqlite", "mysql"}:
        detected.discard("sql")

    local_adapters: list[str] = []
    if "go" in detected and detected & {"templ", "htmx", "alpine", "datastar"}:
        local_adapters.append("go-hypermedia")

    shadcn_pointer = (
        "huntabyte/shadcn-svelte@shadcn-svelte"
        if "svelte" in detected
        else "shadcn@latest mcp (ui.shadcn.com/docs/mcp)"
    )

    pointer_map = {
        "svelte": "sveltejs/ai-tools@svelte-code-writer + @sveltejs/mcp + svelte.dev/llms.txt (~418 tok index)",
        "nextjs": "vercel-labs/agent-skills@vercel-react-best-practices + next-devtools-mcp + nextjs.org/docs/llms.txt (grep/section only; never llms-full.txt)",
        "react": "vercel-labs/agent-skills@vercel-react-best-practices (~1.9k tok)",
        "tailwind": "vercel-labs/agent-skills@web-design-guidelines (~607 tok) + Context7",
        "shadcn": shadcn_pointer,
        "typescript": "microsoft/typescript-skills (typescript-strict) / wshobson/agents@typescript-advanced-types",
        "nestjs": "nestjs/agent-skills (nestjs, nestjs-feature, nestjs-data) + nestjs.com/llms.txt (~1.65k tok) + @nestjs/mcp",
        "nodejs-backend": "wshobson/agents@nodejs-backend-patterns + Context7",
        "python": "Context7 / skills find python",
        "fastapi": "Context7 / skills find fastapi",
        "postgresql": "supabase/agent-skills@supabase-postgres-best-practices (~890 tok)",
        "rust": "apollographql/skills@rust-best-practices + leonardomso/rust-skills + rust-analyzer MCP",
        "go": "samber/cc-skills-golang@golang-code-style / @golang-testing / @golang-error-handling",
        "terraform": "antonbabenko/terraform-skill (+ devops-engineer skill -> references/iac-and-k8s.md)",
        "kubernetes": "devops-engineer skill -> references/iac-and-k8s.md + Context7",
    }

    upstream_pointers = {}
    for key in sorted(detected):
        if key in pointer_map:
            if key == "go" and "go-hypermedia" in local_adapters:
                upstream_pointers["go"] = f"Local go-hypermedia skill + optional {pointer_map['go']}"
            else:
                upstream_pointers[key] = pointer_map[key]

    state_info = inspect_project_state(root, candidates, detected)

    result: dict[str, object] = {
        "root": str(root.resolve()),
        **state_info,
        "detected": sorted(detected),
        "local_adapters": local_adapters,
        "upstream_pointers": upstream_pointers,
    }
    pkg_mgr = detect_js_package_manager(root, root_pkg)
    if pkg_mgr:
        result["package_manager"] = pkg_mgr
    return result


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    if not target.exists():
        print(json.dumps({"error": f"Path does not exist: {target}"}))
        return 1
    print(json.dumps(detect_repo(target), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
