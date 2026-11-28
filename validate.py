#!/usr/bin/env python3
"""Validate every skill folder in this repo against the Agent Skills spec.

Checks (https://agentskills.io/specification):
  - every non-hidden folder at the repo root is a skill (contains SKILL.md)
  - SKILL.md starts with YAML frontmatter using only spec fields
  - name: 1-64 chars, a-z 0-9 and single hyphens, no leading/trailing hyphen,
    matches the folder name
  - description: present, 1-1024 chars
  - compatibility (if present): 1-500 chars; metadata (if present): string map
  - warns if SKILL.md body is over 500 lines

Standard library only. Usage: python3 validate.py [repo_dir]
"""
import re
import sys
from pathlib import Path

ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RESERVED_NAMES = {"synced"}  # reserved by Claude Code in ~/.claude/skills


def unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'")
    if len(value) >= 2 and value[0] == value[-1] == '"':
        return value[1:-1].encode().decode("unicode_escape")
    return value


def parse_frontmatter(text: str):
    """Parse the small YAML subset skills use: top-level scalars, block
    scalars (| or >), and a one-level `metadata:` map. Returns (fields, body, errors)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text, ["SKILL.md must start with '---' frontmatter"]
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None, text, ["frontmatter is not closed with '---'"]

    fields, errors = {}, []
    fm, i = lines[1:end], 0
    while i < len(fm):
        line = fm[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        if "\t" in line:
            errors.append(f"frontmatter line {i + 2}: tabs are not allowed in YAML")
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            errors.append(f"frontmatter line {i + 2}: expected 'key: value', got {line!r}")
            i += 1
            continue
        key, raw = m.group(1), m.group(2).strip()
        if key in fields:
            errors.append(f"duplicate field '{key}'")
        i += 1
        # collect indented continuation lines
        block = []
        while i < len(fm) and (fm[i].startswith((" ", "\t")) or not fm[i].strip()):
            block.append(fm[i])
            i += 1
        if raw in ("|", ">", "|-", ">-", "|+", ">+"):
            parts = [b.strip() for b in block]
            fields[key] = ("\n" if raw.startswith("|") else " ").join(p for p in parts if p).strip()
        elif raw == "" and block:
            mapping = {}
            for b in block:
                if not b.strip():
                    continue
                mm = re.match(r"^\s+([A-Za-z0-9_.-]+):\s*(.*)$", b)
                if not mm or mm.group(2).strip() == "":
                    errors.append(f"'{key}': expected 'key: value' entries, got {b.strip()!r}")
                    continue
                mapping[mm.group(1)] = unquote(mm.group(2))
            fields[key] = mapping
        else:
            value = unquote(raw)
            if block:  # plain multi-line scalar
                value = " ".join([value] + [b.strip() for b in block if b.strip()])
            if ": " in value and not raw[:1] in ("'", '"'):
                errors.append(f"'{key}': unquoted value contains ': ' (quote the whole value)")
            fields[key] = value
    return fields, "\n".join(lines[end + 1:]), errors


def check_skill(folder: Path):
    errors, warnings = [], []
    skill_md = folder / "SKILL.md"
    fields, body, parse_errors = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    errors += parse_errors
    if fields is None:
        return errors, warnings

    for key in fields:
        if key not in ALLOWED_FIELDS:
            errors.append(f"unknown field '{key}' (spec allows: {', '.join(sorted(ALLOWED_FIELDS))})")

    name = fields.get("name")
    if not isinstance(name, str) or not name:
        errors.append("'name' is required")
    else:
        if len(name) > 64:
            errors.append(f"'name' is {len(name)} chars (max 64)")
        if not NAME_RE.match(name):
            errors.append(f"'name' {name!r} must be lowercase a-z, 0-9 and single hyphens, "
                          "not starting or ending with a hyphen")
        if name != folder.name:
            errors.append(f"'name' {name!r} must match folder name {folder.name!r}")
        if name in RESERVED_NAMES:
            errors.append(f"'name' {name!r} is reserved by Claude Code")

    desc = fields.get("description")
    if not isinstance(desc, str) or not desc.strip():
        errors.append("'description' is required and must be non-empty")
    elif len(desc) > 1024:
        errors.append(f"'description' is {len(desc)} chars (max 1024)")

    compat = fields.get("compatibility")
    if compat is not None and (not isinstance(compat, str) or not 1 <= len(compat) <= 500):
        errors.append("'compatibility' must be 1-500 chars")

    meta = fields.get("metadata")
    if meta is not None and not isinstance(meta, dict):
        errors.append("'metadata' must be a map of string keys to string values")

    for key in ("license", "allowed-tools"):
        if key in fields and not isinstance(fields[key], str):
            errors.append(f"'{key}' must be a string")

    body_lines = len(body.splitlines())
    if body_lines > 500:
        warnings.append(f"SKILL.md body is {body_lines} lines (spec recommends < 500; move detail to references/)")
    return errors, warnings


def main() -> int:
    repo = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent).resolve()
    failed = False
    # Hidden folders (.github, .idea) and the gitignored private/ fallback are not skills.
    # Validate private skills separately with: python3 validate.py private
    dirs = sorted(p for p in repo.iterdir()
                  if p.is_dir() and not p.name.startswith(".") and p.name != "private")
    if not dirs:
        print("No skill folders found.")
    for folder in dirs:
        if not (folder / "SKILL.md").is_file():
            print(f"FAIL {folder.name}/: not a skill (no SKILL.md). Only skill folders may sit at the repo root.")
            failed = True
            continue
        errors, warnings = check_skill(folder)
        for w in warnings:
            print(f"WARN {folder.name}: {w}")
        if errors:
            failed = True
            for e in errors:
                print(f"FAIL {folder.name}: {e}")
        else:
            print(f"OK   {folder.name}")
    print("\nValidation failed." if failed else f"\nAll {len(dirs)} skill(s) valid.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
