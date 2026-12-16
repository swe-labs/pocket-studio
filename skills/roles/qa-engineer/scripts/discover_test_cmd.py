#!/usr/bin/env python3
"""Discover deterministic test, lint, and typecheck commands in a repo."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def discover(root: Path) -> dict[str, object]:
    commands: list[dict[str, str]] = []

    pkg = root / "package.json"
    if pkg.is_file():
        try:
            scripts = json.loads(pkg.read_text(encoding="utf-8", errors="ignore")).get("scripts", {})
            if isinstance(scripts, dict):
                runner = "pnpm" if (root / "pnpm-lock.yaml").is_file() else "npm run"
                for key in ("test", "test:unit", "test:e2e", "lint", "typecheck", "check", "build"):
                    if key in scripts:
                        cmd = f"pnpm {key}" if runner == "pnpm" else (f"npm {key}" if key == "test" else f"npm run {key}")
                        commands.append({"source": "package.json", "kind": key, "command": cmd})
        except json.JSONDecodeError:
            pass

    if (root / "go.mod").is_file():
        if any(root.rglob("*.templ")):
            commands.append({"source": "go.mod+templ", "kind": "codegen", "command": "templ generate"})
        commands.append({"source": "go.mod", "kind": "test", "command": "go test ./..."})
        commands.append({"source": "go.mod", "kind": "vet", "command": "go vet ./..."})

    if (root / "Cargo.toml").is_file():
        commands.append({"source": "Cargo.toml", "kind": "test", "command": "cargo test"})
        commands.append({"source": "Cargo.toml", "kind": "lint", "command": "cargo clippy --all-targets"})

    if (root / "pyproject.toml").is_file() or (root / "pytest.ini").is_file():
        commands.append({"source": "python", "kind": "test", "command": "pytest"})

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
