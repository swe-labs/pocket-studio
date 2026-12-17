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
THINK_BLOCK_RE = re.compile(r"<(?:think|reasoning)>.*?</(?:think|reasoning)>", re.S | re.I)
FENCE_RE = re.compile(r"```(?:json)?\s*(.*?)```", re.S | re.I)


def strip_reasoning(text: str) -> str:
    """Remove <think>/<reasoning> blocks and orphan closing tags (e.g. llama.cpp templates)."""
    cleaned = THINK_BLOCK_RE.sub("", text)
    for close_tag in ("</think>", "</reasoning>"):
        if close_tag in cleaned.lower():
            cleaned = re.split(close_tag, cleaned, flags=re.I)[-1]
    return re.sub(r"<(?:think|reasoning)>.*", "", cleaned, flags=re.S | re.I).strip()


def extract_message_text(msg: dict[str, object]) -> str:
    """Extract clean assistant text from string/parts content or reasoning_content fallback."""
    content = msg.get("content")
    if isinstance(content, list):
        content = "".join(str(p.get("text", "")) for p in content if isinstance(p, dict) and p.get("type") == "text")
    text = strip_reasoning(content) if isinstance(content, str) else ""
    if text:
        return text
    reasoning = msg.get("reasoning_content")
    return strip_reasoning(reasoning) if isinstance(reasoning, str) else ""


def parse_json_object(raw: str) -> dict[str, object] | None:
    """Extract a valid JSON object from raw, fenced, or prose-wrapped output."""
    cleaned = strip_reasoning(raw)
    candidates = [m.strip() for m in FENCE_RE.findall(cleaned)] + [cleaned]
    decoder = json.JSONDecoder()
    for chunk in candidates:
        for idx in (i for i, ch in enumerate(chunk) if ch == "{"):
            try:
                obj, _ = decoder.raw_decode(chunk, idx)
                if isinstance(obj, dict):
                    return obj
            except json.JSONDecodeError:
                continue
    return None


def parse_trigger_name(raw: str, known: set[str]) -> str:
    """Extract exact selected skill name or 'none' cleanly from judge output."""
    cleaned = strip_reasoning(raw)
    tokens = [
        re.sub(r"^(?:skill|selected|answer)\s*:\s*", "", ln.strip(), flags=re.I).strip("`\"' .,:;")
        for ln in cleaned.splitlines()
        if ln.strip()
    ]
    for tok in tokens:
        if tok in known or tok.lower() == "none":
            return "none" if tok.lower() == "none" else tok
    for k in sorted(known, key=len, reverse=True):
        if re.search(rf"\b{re.escape(k)}\b", cleaned):
            return k
    return tokens[0] if tokens else ""


def load_skills() -> list[tuple[str, str, Path]]:
    """Return sorted (name, description, skill_dir) tuples from skills/**/SKILL.md."""
    skills: list[tuple[str, str, Path]] = []
    for sf in sorted((ROOT / "skills").rglob("SKILL.md")):
        parts = sf.read_text(encoding="utf-8").split("---\n", 2)
        if len(parts) < 3:
            continue
        name_m, desc_m = re.search(r"^name:\s*(.+)$", parts[1], re.M), re.search(r"^description:\s*(.+)$", parts[1], re.M)
        if name_m and desc_m:
            skills.append((name_m.group(1).strip().strip("\"'"), desc_m.group(1).strip().strip("\"'"), sf.parent))
    return skills


def chat(base_url: str, api_key: str, model: str, system: str, prompt: str, temp: float = 0.0) -> str:
    """Call OpenAI-compatible /chat/completions using stdlib urllib."""
    endpoint = f"{base_url.rstrip('/')}/chat/completions"
    if not endpoint.startswith(("http://", "https://")):
        raise ValueError(f"Unsupported base_url scheme (expected http:// or https://): {base_url}")
    body = json.dumps({"model": model, "temperature": temp, "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}]}).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=body,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    choices = data.get("choices") if isinstance(data, dict) else None
    if not isinstance(choices, list) or not choices or not isinstance(choices[0], dict):
        raise RuntimeError(f"Unexpected completion response from {endpoint}: {str(data)[:240]}")
    msg = choices[0].get("message")
    return extract_message_text(msg if isinstance(msg, dict) else {})


def judge_assertions(base_url: str, api_key: str, model: str, prompt: str, reply: str, assertions: list[str]) -> dict[str, object]:
    """Grade model reply against atomic assertions and return pass/fail counts."""
    sys_msg = 'Strict evaluator. Return ONLY valid JSON: {"results": [{"assertion": "...", "pass": true, "reason": "..."}]}.'
    user_msg = f"User prompt:\n{prompt}\n\nAssistant reply:\n{reply}\n\nAssertions:\n" + "\n".join(f"- {a}" for a in assertions)
    raw = chat(base_url, api_key, model, sys_msg, user_msg)
    parsed = parse_json_object(raw)
    if parsed and isinstance(parsed.get("results"), list):
        results = parsed["results"]
        return {"passed": sum(1 for r in results if isinstance(r, dict) and r.get("pass") is True), "total": len(assertions), "details": results}
    return {"passed": 0, "total": len(assertions), "raw": raw[:300]}


def judge_trigger(base_url: str, api_key: str, model: str, roster: str, known: set[str], prompt: str) -> str:
    """Ask the model to pick the single best matching skill name (or 'none')."""
    sys_msg = f"Select the SINGLE best matching skill name from this roster, or 'none'. Reply with ONLY the exact name.\n\n{roster}"
    return parse_trigger_name(chat(base_url, api_key, model, sys_msg, prompt), known)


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
    known = {s[0] for s in all_skills}
    roster = "\n".join(f"- {name}: {desc}" for name, desc, _ in all_skills)
    wanted = {s.strip() for s in args.skill.split(",") if s.strip()} if args.skill else None
    selected = [s for s in all_skills if wanted is None or s[0] in wanted]
    if wanted and len(selected) != len(wanted):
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

        trig_ok = off_pass = on_pass = total_asserts = 0
        case_rows = []
        for c in cases:
            picked = judge_trigger(args.base_url, args.api_key, args.model, roster, known, c["prompt"])
            should = bool(c.get("should_trigger"))
            matched = (picked == name) == should
            trig_ok += int(matched)
            row: dict[str, object] = {"id": c["id"], "trigger_ok": matched, "picked": picked}
            if should:
                assertions = list(c.get("assertions", []))
                total_asserts += len(assertions)
                for mode_key, sys_prompt in (("off", BASELINE_SYS), ("on", skill_sys)):
                    if args.mode in ("compare", mode_key):
                        g = judge_assertions(args.base_url, args.api_key, args.model, c["prompt"], chat(args.base_url, args.api_key, args.model, sys_prompt, c["prompt"]), assertions)
                        if mode_key == "off":
                            off_pass += int(g["passed"])
                        else:
                            on_pass += int(g["passed"])
                        row[mode_key] = f"{g['passed']}/{g['total']}"
            case_rows.append(row)
        entry.update({"trigger": f"{trig_ok}/{len(cases)}", "off": f"{off_pass}/{total_asserts}" if args.mode in ("compare", "off") else "skipped", "on": f"{on_pass}/{total_asserts}" if args.mode in ("compare", "on") else "skipped", "results": case_rows})
        report.append(entry)

    if args.json:
        print(json.dumps({"mode": args.mode, "dry_run": args.dry_run, "skills": report}, indent=2))
    else:
        for r in report:
            print(f"[DRY-RUN] {r['skill']}: {r['cases']} cases ({r['positive']}+/{r['negative']}-), {r['assertions']} assertions, SKILL.md {r['skill_chars']} chars" if args.dry_run else f"{r['skill']}: trigger={r['trigger']} | OFF={r['off']} | ON={r['on']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
