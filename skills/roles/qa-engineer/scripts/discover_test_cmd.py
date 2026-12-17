#!/usr/bin/env python3
"""Discover deterministic test, lint, and typecheck commands in a repo."""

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
    ".venv",
    "venv",
    "vendor",
}

MANIFESTS = ("package.json", "go.mod", "Cargo.toml", "pyproject.toml", "pytest.ini")
JS_SCRIPT_KEYS = (
    "test",
    "test:unit",
    "test:integration",
    "test:e2e",
    "lint",
    "typecheck",
    "check",
    "build",
)


def has_bounded_file(root: Path, suffixes: tuple[str, ...], max_depth: int = 4) -> bool:
    """Return True if any file matching suffixes exists within max_depth, skipping vendor/build dirs."""
    root_depth = len(root.parts)
    for dirpath, dirnames, filenames in os.walk(root):
        current = Path(dirpath)
        depth = len(current.parts) - root_depth
        dirnames[:] = [d for d in sorted(dirnames) if d not in SKIP_DIRS and depth < max_depth]
        if any(fname.endswith(suffixes) for fname in filenames):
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
            elif any((child / m).is_file() for m in MANIFESTS):
                roots.append(child)
    return roots[:20]


def detect_js_runner(pkg_dir: Path, root: Path, pkg_data: dict[str, object]) -> str:
    """Detect JS package manager from local/root lockfiles or packageManager field."""
    search_dirs = [pkg_dir] if pkg_dir == root else [pkg_dir, root]
    for directory in search_dirs:
        if (directory / "pnpm-lock.yaml").is_file():
            return "pnpm"
        if (directory / "bun.lock").is_file() or (directory / "bun.lockb").is_file():
            return "bun"
        if (directory / "yarn.lock").is_file():
            return "yarn"
        if (directory / "package-lock.json").is_file():
            return "npm"

    pkg_mgr = pkg_data.get("packageManager")
    if isinstance(pkg_mgr, str):
        for name in ("pnpm", "bun", "yarn", "npm"):
            if pkg_mgr.startswith(f"{name}@"):
                return name
    return "npm"


def format_js_cmd(runner: str, key: str) -> str:
    """Format package.json script invocation without colliding with built-in subcommands."""
    if runner == "bun":
        # Avoid Bun's built-in `bun test` runner when invoking package.json scripts.
        return f"bun run {key}"
    if runner == "npm":
        return "npm test" if key == "test" else f"npm run {key}"
    if runner == "yarn":
        return "yarn test" if key == "test" else f"yarn run {key}"
    return f"{runner} {key}"


def detect_python_prefix(py_dir: Path, root: Path) -> str:
    """Detect uv or poetry wrapper if lockfile is present."""
    search_dirs = [py_dir] if py_dir == root else [py_dir, root]
    for directory in search_dirs:
        if (directory / "uv.lock").is_file():
            return "uv run "
        if (directory / "poetry.lock").is_file():
            return "poetry run "
    return ""


def discover_in_dir(target: Path, root: Path) -> list[dict[str, str]]:
    """Discover deterministic commands for a single repo or workspace package."""
    commands: list[dict[str, str]] = []
    rel_cwd = "." if target == root else target.relative_to(root).as_posix()

    pkg = target / "package.json"
    if pkg.is_file():
        try:
            data = json.loads(pkg.read_text(encoding="utf-8", errors="ignore"))
        except (OSError, json.JSONDecodeError):
            data = {}
        if isinstance(data, dict):
            scripts = data.get("scripts")
            if isinstance(scripts, dict):
                runner = detect_js_runner(target, root, data)
                for key in JS_SCRIPT_KEYS:
                    if key in scripts:
                        commands.append(
                            {
                                "source": "package.json",
                                "cwd": rel_cwd,
                                "kind": key,
                                "command": format_js_cmd(runner, key),
                            }
                        )

    if (target / "go.mod").is_file():
        if has_bounded_file(target, (".templ",)):
            commands.append({"source": "go.mod+templ", "cwd": rel_cwd, "kind": "codegen", "command": "templ generate"})
        commands.append({"source": "go.mod", "cwd": rel_cwd, "kind": "test", "command": "go test ./..."})
        commands.append({"source": "go.mod", "cwd": rel_cwd, "kind": "vet", "command": "go vet ./..."})

    if (target / "Cargo.toml").is_file():
        commands.append({"source": "Cargo.toml", "cwd": rel_cwd, "kind": "test", "command": "cargo test"})
        commands.append(
            {"source": "Cargo.toml", "cwd": rel_cwd, "kind": "lint", "command": "cargo clippy --all-targets"}
        )

    pyproject = target / "pyproject.toml"
    if pyproject.is_file() or (target / "pytest.ini").is_file():
        prefix = detect_python_prefix(target, root)
        commands.append({"source": "python", "cwd": rel_cwd, "kind": "test", "command": f"{prefix}pytest"})
        pyproject_text = ""
        if pyproject.is_file():
            try:
                pyproject_text = pyproject.read_text(encoding="utf-8", errors="ignore")[:64_000]
            except OSError:
                pyproject_text = ""
        if "[tool.ruff" in pyproject_text or (target / "ruff.toml").is_file() or (target / ".ruff.toml").is_file():
            commands.append({"source": "python", "cwd": rel_cwd, "kind": "lint", "command": f"{prefix}ruff check ."})

    return commands


def discover(root: Path) -> dict[str, object]:
    commands: list[dict[str, str]] = []
    for candidate in candidate_roots(root):
        commands.extend(discover_in_dir(candidate, root))
    return {"root": str(root.resolve()), "commands": commands}


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    if not target.exists():
        print(json.dumps({"error": f"Path does not exist: {target}"}))
        return 1
    print(json.dumps(discover(target), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
