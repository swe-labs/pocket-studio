#!/usr/bin/env python3
"""Lightweight repository stack detector for Pocket Studio workflows."""

from __future__ import annotations

import json
import os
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
    "vendor",
}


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


def candidate_roots(root: Path) -> list[Path]:
    """Return root plus shallow monorepo package roots."""
    roots = [root]
    for child in sorted(root.iterdir()):
        if child.is_dir() and child.name not in SKIP_DIRS:
            if child.name in {"apps", "packages", "services"}:
                roots.extend(sorted(p for p in child.iterdir() if p.is_dir() and p.name not in SKIP_DIRS))
            elif any((child / m).is_file() for m in ("package.json", "go.mod", "Cargo.toml")):
                roots.append(child)
    return roots[:20]


def detect_package_json(pkg_dir: Path) -> set[str]:
    """Extract major JS/TS ecosystem markers from package.json and config files."""
    markers: set[str] = set()
    pkg_path = pkg_dir / "package.json"
    if pkg_path.is_file():
        try:
            data = json.loads(read_text(pkg_path))
        except json.JSONDecodeError:
            data = {}

        deps: dict[str, str] = {}
        for key in ("dependencies", "devDependencies", "peerDependencies"):
            section = data.get(key)
            if isinstance(section, dict):
                deps.update(section)

        checks = {
            "svelte": ("svelte", "@sveltejs/kit"),
            "nextjs": ("next",),
            "react": ("react", "react-dom"),
            "nestjs": ("@nestjs/core",),
            "tailwind": ("tailwindcss", "@tailwindcss/vite", "@tailwindcss/postcss"),
            "typescript": ("typescript",),
            "postgresql": ("pg", "postgres", "@neondatabase/serverless", "drizzle-orm", "prisma", "@prisma/client"),
            "htmx": ("htmx.org",),
            "alpine": ("alpinejs",),
            "datastar": ("@starfederation/datastar",),
        }
        for label, packages in checks.items():
            if any(pkg in deps for pkg in packages):
                markers.add(label)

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
    if any((pkg_dir / f).is_file() for f in ("drizzle.config.ts", "drizzle.config.js", "prisma/schema.prisma")):
        markers.add("postgresql")
    return markers


def detect_go(go_dir: Path, root: Path) -> set[str]:
    """Detect Go and hypermedia companions."""
    go_mod = go_dir / "go.mod"
    if not go_mod.is_file():
        return set()
    content = read_text(go_mod).lower()
    markers = {"go"}
    templ_files = iter_bounded_files(root, (".templ",), max_files=25)
    html_files = iter_bounded_files(root, (".html",), max_files=25)
    if "templ" in content or templ_files:
        markers.add("templ")
    if "datastar" in content:
        markers.add("datastar")
    if any(tok in content for tok in ("pgx", "lib/pq", "sqlc", "postgres")):
        markers.add("postgresql")
    if any((go_dir / f).is_file() for f in ("sqlc.yaml", "sqlc.yml")):
        markers.add("postgresql")
    for path in templ_files + html_files:
        snippet = read_text(path, 32_000).lower()
        if "hx-" in snippet or "htmx" in snippet:
            markers.add("htmx")
        if "x-data" in snippet or "alpine" in snippet:
            markers.add("alpine")
        if "data-signals" in snippet or "datastar" in snippet:
            markers.add("datastar")
    return markers


def detect_repo(root: Path) -> dict[str, object]:
    """Detect stacks and map them to local adapters vs. dynamic pointers."""
    detected: set[str] = set()
    for candidate in candidate_roots(root):
        detected |= detect_package_json(candidate)
        detected |= detect_go(candidate, root)
        if (candidate / "Cargo.toml").is_file():
            detected.add("rust")

    if any((root / f).is_file() for f in ("Dockerfile", "compose.yml", "docker-compose.yml")):
        detected.add("docker")
    if iter_bounded_files(root, (".sql",), max_files=5):
        detected.add("postgresql")

    local_adapters: list[str] = []
    if "go" in detected and detected & {"templ", "htmx", "alpine", "datastar"}:
        local_adapters.append("skills/stacks/go-hypermedia")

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
        "postgresql": "supabase/agent-skills@supabase-postgres-best-practices (~890 tok)",
        "rust": "apollographql/skills@rust-best-practices + leonardomso/rust-skills + rust-analyzer MCP",
        "go": "samber/cc-skills-golang@golang-code-style / @golang-testing / @golang-error-handling",
    }

    upstream_pointers = {}
    for key in sorted(detected):
        if key in pointer_map:
            if key == "go" and "skills/stacks/go-hypermedia" in local_adapters:
                upstream_pointers["go"] = f"Local go-hypermedia + optional {pointer_map['go']}"
            else:
                upstream_pointers[key] = pointer_map[key]

    return {
        "root": str(root.resolve()),
        "detected": sorted(detected),
        "local_adapters": local_adapters,
        "upstream_pointers": upstream_pointers,
    }


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    if not target.exists():
        print(json.dumps({"error": f"Path does not exist: {target}"}))
        return 1
    print(json.dumps(detect_repo(target), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
