#!/usr/bin/env python3
"""Validate voice intake files and (optionally) generated prompt structure.

Run from `voice-agent-prompts/`:

  python3 tools/parse_voice_intake.py intakes/en-IN/foo.voice-intake.txt
  python3 tools/parse_voice_intake.py --all-intakes
  python3 tools/parse_voice_intake.py --check-prompt prompts/en-IN/foo.md
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOWED_TAGS = {"locale", "usecase", "output", "rules", "playbook", "flow"}
END_MARKER = "----- END OF PROMPT -----"


def parse_directives(text: str) -> tuple[dict[str, list[str]], str]:
    lines = text.splitlines()
    tags: dict[str, list[str]] = {k: [] for k in ALLOWED_TAGS}
    i = 0
    while i < len(lines):
        raw = lines[i]
        line = raw.strip()
        if not line:
            i += 1
            continue
        if not line.startswith("@"):
            break
        m = re.match(r"^@(\w+)\s+(.*)$", line)
        if not m:
            raise ValueError(f"Bad directive line {i + 1}: {raw!r}")
        key, val = m.group(1).lower(), m.group(2).strip()
        if key not in ALLOWED_TAGS:
            raise ValueError(f"Unknown tag @{key} on line {i + 1}")
        tags[key].append(val)
        i += 1
    body = "\n".join(lines[i:])
    return tags, body


def required_h2_titles() -> list[str]:
    p = ROOT / "VOICE_AGENT_PROMPT_MASTER_STRUCTURE.md"
    if not p.is_file():
        return []
    titles: list[str] = []
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            t = line[3:].strip()
            if t == "Fixed closing marker":
                break
            if t:
                titles.append(t)
    return titles


def extract_prompt_h2s(text: str) -> list[str]:
    """H2 titles in order of first appearance (## only)."""
    out: list[str] = []
    for line in text.splitlines():
        if line.startswith("## "):
            t = line[3:].strip()
            if t:
                out.append(t)
    return out


def has_end_marker(text: str) -> bool:
    for line in reversed(text.strip().splitlines()):
        s = line.strip()
        if s:
            return s == END_MARKER
    return False


def validate_prompt_against_master(path: Path) -> list[str]:
    """Return list of error strings (empty if OK)."""
    errors: list[str] = []
    if not path.is_file():
        errors.append(f"Prompt file not found: {path}")
        return errors
    text = path.read_text(encoding="utf-8")
    need = required_h2_titles()
    got = extract_prompt_h2s(text)
    if not need:
        errors.append("Could not load H2 list from VOICE_AGENT_PROMPT_MASTER_STRUCTURE.md")
        return errors
    if got != need:
        errors.append(
            f"H2 mismatch in {path}:\n  want: {need}\n  got:  {got}"
        )
    if not has_end_marker(text):
        errors.append(f"Missing or wrong end marker in {path} (need exact line: {END_MARKER!r})")
    return errors


def validate_paths(tags: dict[str, list[str]]) -> list[str]:
    errors: list[str] = []
    outs = tags.get("output") or []
    if not outs:
        errors.append("At least one @output is required.")
    for p in outs:
        if ".." in p or p.startswith("/"):
            errors.append(f"@output must be relative with no '..': {p!r}")
            continue
        target = (ROOT / p).resolve()
        try:
            target.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f"@output escapes project root: {p!r}")
    for key in ("rules", "playbook"):
        for p in tags.get(key) or []:
            if ".." in p or p.startswith("/"):
                errors.append(f"@{key} must be relative with no '..': {p!r}")
                continue
            fp = (ROOT / p).resolve()
            try:
                fp.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"@{key} escapes project root: {p!r}")
                continue
            if not fp.is_file():
                errors.append(f"Missing file for @{key}: {p}")
    return errors


def validate_intake_file(intake_path: Path, check_outputs: bool) -> list[str]:
    all_errs: list[str] = []
    try:
        text = intake_path.read_text(encoding="utf-8")
        tags, _body = parse_directives(text)
    except ValueError as e:
        return [str(e)]
    all_errs.extend(validate_paths(tags))
    if all_errs:
        return all_errs
    if not check_outputs:
        return []
    for out in tags.get("output") or []:
        op = (ROOT / out).resolve()
        if op.is_file() and op.suffix.lower() == ".md":
            all_errs.extend(validate_prompt_against_master(op))
    return all_errs


def iter_intake_files() -> list[Path]:
    base = ROOT / "intakes"
    if not base.is_dir():
        return []
    return sorted(
        p
        for p in base.rglob("*.voice-intake.txt")
        if p.is_file() and not p.name.startswith("_")
    )


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate voice intakes and generated prompts")
    ap.add_argument("intake", nargs="?", help="Path to a .voice-intake.txt file")
    ap.add_argument(
        "--all-intakes",
        action="store_true",
        help="Validate every intakes/**/*.voice-intake.txt and each existing @output prompt",
    )
    ap.add_argument(
        "--check-prompt",
        metavar="PATH",
        help="Validate a single generated prompt .md against the master H2 list and end marker",
    )
    args = ap.parse_args()

    if args.check_prompt:
        p = Path(args.check_prompt)
        if not p.is_absolute():
            p = Path.cwd() / p
        errs = validate_prompt_against_master(p)
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1 if errs else 0

    if args.all_intakes:
        intakes = iter_intake_files()
        if not intakes:
            print("ERROR: no intakes/**/*.voice-intake.txt found", file=sys.stderr)
            return 1
        failed = False
        for ip in intakes:
            try:
                rel = ip.relative_to(ROOT)
            except ValueError:
                rel = ip
            errs = validate_intake_file(ip, check_outputs=True)
            if errs:
                failed = True
                print(f"--- {rel} ---", file=sys.stderr)
                for e in errs:
                    print(f"ERROR: {e}", file=sys.stderr)
            else:
                print("OK:", rel)
        return 1 if failed else 0

    if not args.intake:
        ap.print_help()
        return 2

    intake_path = Path(args.intake)
    if not intake_path.is_absolute():
        intake_path = Path.cwd() / intake_path
    errs = validate_intake_file(intake_path, check_outputs=True)
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    try:
        text = intake_path.read_text(encoding="utf-8")
        tags, _b = parse_directives(text)
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    try:
        rel = intake_path.relative_to(Path.cwd())
    except ValueError:
        rel = intake_path
    print("OK:", rel)
    print(" locale:", tags.get("locale"))
    print(" usecase:", tags.get("usecase"))
    print(" flow:", tags.get("flow"))
    print(" outputs:", tags.get("output"))
    print(" rules:", tags.get("rules"))
    print(" playbook:", tags.get("playbook"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
