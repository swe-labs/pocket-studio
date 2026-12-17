#!/usr/bin/env python3
"""OpenAI-compatible skill OFF vs. ON eval runner (<200 lines, pure stdlib)."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASELINE_SYS = "You are a software engineering assistant. Answer concisely and concretely."


def load_skills() -> list[tuple[str, str, Path]]:
    """Return sorted (name, description, skill_dir) tuples from skills/**/SKILL.md."""
    skills: list[tuple[str, str, Path]] = []
    for sf in sorted((ROOT / "skills").rglob("SKILL.md")):
        text = sf.read_text(encoding="utf-8")
        parts = text.split("---\n", 2)
        if len(parts) < 3:
            continue
        fm = parts[1]
        name_m = re.search(r"^name:\s*(.+)$", fm, re.M)
        desc_m = re.search(r"^description:\s*(.+)$", fm, re.M)
        if name_m and desc_m:
            skills.append(
                (
                    name_m.group(1).strip().strip('"').strip("'"),
                    desc_m.group(1).strip().strip('"').strip("'"),
                    sf.parent,
                )
            )
    return skills


def chat(base_url: str, api_key: str, model: str, system: str, prompt: str, temp: float = 0.0) -> str:
    """Call OpenAI-compatible /chat/completions using stdlib urllib."""
    url = f"{base_url.rstrip('/')}/chat/completions"
    body = json.dumps(
        {
            "model": model,
            "temperature": temp,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}],
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return str(data["choices"][0]["message"]["content"]).strip()


def judge_assertions(
    base_url: str, api_key: str, model: str, prompt: str, reply: str, assertions: list[str]
) -> dict[str, object]:
    """Grade model reply against atomic assertions and return pass/fail counts."""
    sys_msg = (
        "Strict evaluator. Return ONLY valid JSON: "
        '{"results": [{"assertion": "...", "pass": true, "reason": "..."}]}.'
    )
    user_msg = (
        f"User prompt:\n{prompt}\n\nAssistant reply:\n{reply}\n\n"
        f"Assertions to verify:\n" + "\n".join(f"- {a}" for a in assertions)
    )
    raw = chat(base_url, api_key, model, sys_msg, user_msg)
    match = re.search(r"\{.*\}", raw, re.S)
    try:
        parsed = json.loads(match.group(0) if match else raw)
        results = parsed.get("results", [])
        passed = sum(1 for r in results if isinstance(r, dict) and r.get("pass") is True)
        return {"passed": passed, "total": len(assertions), "details": results}
    except (json.JSONDecodeError, AttributeError):
        return {"passed": 0, "total": len(assertions), "raw": raw[:300]}


def judge_trigger(base_url: str, api_key: str, model: str, roster: str, prompt: str) -> str:
    """Ask the model to pick the single best matching skill name (or 'none')."""
    sys_msg = f"Select the SINGLE best matching skill name from this roster, or 'none'. Reply with ONLY the exact name.\n\n{roster}"
    picked = chat(base_url, api_key, model, sys_msg, prompt).splitlines()[0].strip().strip("`\"' ")
    return picked


def main() -> int:
    ap = argparse.ArgumentParser(description="Run Pocket Studio skill OFF vs ON evals.")
    ap.add_argument("--skill", help="Comma-separated skill name(s) to evaluate")
    ap.add_argument("--mode", choices=("compare", "on", "off"), default="compare")
    ap.add_argument("--base-url", default=os.getenv("OPENAI_BASE_URL", "http://127.0.0.1:9931/v1"))
    ap.add_argument("--model", default=os.getenv("OPENAI_MODEL", "default"))
    ap.add_argument("--api-key", default=os.getenv("OPENAI_API_KEY", "local"))
    ap.add_argument("--limit", type=int, default=0, help="Max cases per skill (0 = all)")
    ap.add_argument("--dry-run", action="store_true", help="Print plan and payload sizes with zero API calls")
    ap.add_argument("--json", action="store_true", help="Print JSON summary")
    args = ap.parse_args()

    all_skills = load_skills()
    roster = "\n".join(f"- {name}: {desc}" for name, desc, _ in all_skills)
    wanted = {s.strip() for s in args.skill.split(",") if s.strip()} if args.skill else None
    selected = [s for s in all_skills if wanted is None or s[0] in wanted]
    if wanted and len(selected) != len(wanted):
        known = {s[0] for s in all_skills}
        print(f"Unknown skill(s): {sorted(wanted - known)}", file=sys.stderr)
        return 1

    report: list[dict[str, object]] = []
    for name, _, sdir in selected:
        ev = json.loads((sdir / "evals/evals.json").read_text(encoding="utf-8"))
        cases = ev.get("evals", [])[: args.limit] if args.limit > 0 else ev.get("evals", [])
        skill_sys = (sdir / "SKILL.md").read_text(encoding="utf-8")
        entry: dict[str, object] = {"skill": name, "cases": len(cases), "skill_chars": len(skill_sys)}
        if args.dry_run:
            entry["positive"] = sum(1 for c in cases if c.get("should_trigger"))
            entry["negative"] = sum(1 for c in cases if not c.get("should_trigger"))
            entry["assertions"] = sum(len(c.get("assertions", [])) for c in cases)
            report.append(entry)
            continue

        trig_ok = 0
        off_pass = on_pass = total_asserts = 0
        case_rows = []
        for c in cases:
            picked = judge_trigger(args.base_url, args.api_key, args.model, roster, c["prompt"])
            should = bool(c.get("should_trigger"))
            matched = (picked == name) == should
            trig_ok += int(matched)
            row: dict[str, object] = {"id": c["id"], "trigger_ok": matched, "picked": picked}
            if should:
                assertions = list(c.get("assertions", []))
                total_asserts += len(assertions)
                if args.mode in ("compare", "off"):
                    r_off = chat(args.base_url, args.api_key, args.model, BASELINE_SYS, c["prompt"])
                    g_off = judge_assertions(args.base_url, args.api_key, args.model, c["prompt"], r_off, assertions)
                    off_pass += int(g_off["passed"])
                    row["off"] = f"{g_off['passed']}/{g_off['total']}"
                if args.mode in ("compare", "on"):
                    r_on = chat(args.base_url, args.api_key, args.model, skill_sys, c["prompt"])
                    g_on = judge_assertions(args.base_url, args.api_key, args.model, c["prompt"], r_on, assertions)
                    on_pass += int(g_on["passed"])
                    row["on"] = f"{g_on['passed']}/{g_on['total']}"
            case_rows.append(row)
        entry.update(
            {
                "trigger": f"{trig_ok}/{len(cases)}",
                "off": f"{off_pass}/{total_asserts}" if args.mode in ("compare", "off") else "skipped",
                "on": f"{on_pass}/{total_asserts}" if args.mode in ("compare", "on") else "skipped",
                "results": case_rows,
            }
        )
        report.append(entry)

    if args.json:
        print(json.dumps({"mode": args.mode, "dry_run": args.dry_run, "skills": report}, indent=2))
    else:
        for r in report:
            if args.dry_run:
                print(f"[DRY-RUN] {r['skill']}: {r['cases']} cases ({r['positive']}+/{r['negative']}-), {r['assertions']} assertions, SKILL.md {r['skill_chars']} chars")
            else:
                print(f"{r['skill']}: trigger={r['trigger']} | OFF={r['off']} | ON={r['on']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
