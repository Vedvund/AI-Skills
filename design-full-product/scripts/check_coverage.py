#!/usr/bin/env python3
"""Check a design inventory for missing screens, states and sources.

Usage: check_coverage.py DESIGN_DIR [--stage inventory|progress|final]
                         [--project DIR] [--write-table] [--compact]

Stages:
  inventory  the list is sound:
             - every source maps to a real screen, or is excluded with a reason
             - every screen has a purpose, role, basis and source that exists
             - every screen has the states its kind needs, or a reason to skip them
             - every screen is in a flow (or has a no_flow reason)
             - every role has a flow, and every flow step is a real screen
  progress   the above, plus: every frame recorded so far exists. Lists what is left
  final      the above, plus: approvals recorded, gaps answered, nothing left to
             approve, every state of every approved screen has a real frame, and
             the design system, flow, handoff and spec files exist

It does not judge quality or notice a route that was never listed as a source.

--project      project root, used to check source paths (default: parent of DESIGN_DIR)
--write-table  also write DESIGN_DIR/inventory.md
--compact      also print a short table to paste into the chat

Exits 0 when the stage passes, 1 when it doesn't, 2 if the inventory can't be read.
Standard library only.
"""
import argparse
import json
import re
import sys
from pathlib import Path

EXPECTED = {
    "list": ["DEF", "EMP-1", "LOD", "ERR"],
    "detail": ["DEF", "LOD", "ERR", "NTF"],
    "form": ["DEF", "VAL", "SUB", "ERR", "SUC"],
    "dashboard": ["DEF", "EMP-1", "LOD", "ERR"],
    "search": ["DEF", "EMP-S", "LOD", "ERR"],
    "payment": ["DEF", "VAL", "SUB", "ERR", "SUC"],
    "otp": ["DEF", "VAL", "SUB", "ERR", "EXP", "SUC"],
    "upload": ["DEF", "SUB", "VAL", "ERR", "SUC"],
    "permission": ["DEF", "DNY"],
    "confirm": ["DEF", "SUB", "ERR"],
    "static": ["DEF"],
    "message": ["DEF"],
}
STATES = {"DEF", "EMP-1", "EMP-0", "EMP-S", "PAR", "LOD", "LOM", "SUB", "ERR", "VAL",
          "SUC", "DIS", "NOP", "DNY", "OFF", "NTF", "LCK", "EXP", "CNF"}
# Extra sizes of a web screen: only the states listed for them are needed.
FULL_PLATFORMS = {"web", "mobile", "email"}
PLATFORMS = FULL_PLATFORMS | {"web-768", "web-390", "ios", "android", "push"}
BASES = {"Found", "Derived", "Required", "Proposed"}
STATUSES = {"listed", "approved", "excluded", "future"}
CANVAS_WARN = 400
FILES = ["flows.md", "progress.md", "design-system.md", "tokens.json", "tokens.css", "handoff.md"]
HTML_FILES = ["index.html", "flows.html", "design-system.html", "prototype.html"]


def base(state):
    """ERR.save is a version of ERR."""
    return state.split(".")[0]


def has_text(value):
    return isinstance(value, str) and bool(value.strip())


def source_problem(value, project):
    """Return a problem with a 'path[:line]' / 'path#section' reference, or None."""
    if not has_text(value):
        return "has no source"
    if re.match(r"(rule|user|proposed):\s*\S", value):
        return None
    m = re.fullmatch(r"(.*?)(?:#.*|:(\d+)(?:-(\d+))?)?", value.strip())
    path, line = project / m[1], int(m[3] or m[2] or 0)
    if not path.exists():
        return f"source not found in the project: {m[1]}"
    if line and path.is_file():
        count = len(path.read_text(encoding="utf-8", errors="replace").splitlines())
        if line > count:
            return f"{m[1]} has only {count} lines, not {line}"
    return None


def active(screen):
    return screen.get("status") in ("listed", "approved")


def check_inventory(inv, project):
    errors = []
    screens, ids = inv["screens"], set()
    roles = inv["roles"]
    if not screens:
        errors.append("no screens listed")
    if not inv["sources"]:
        errors.append("no sources listed: record every route, endpoint, model, role and notification")
    if not roles:
        errors.append("no roles listed")

    for s in screens:
        sid = s.get("id") or "(screen with no id)"
        if sid in ids:
            errors.append(f"{sid}: duplicate ID")
        ids.add(sid)
        status = s.get("status")
        if status not in STATUSES:
            errors.append(f"{sid}: status must be one of {', '.join(sorted(STATUSES))}")
            continue
        if not active(s):
            if not has_text(s.get("reason")):
                errors.append(f"{sid}: {status} needs a reason")
            continue
        for field in ("name", "type", "module", "purpose"):
            if not has_text(s.get(field)):
                errors.append(f"{sid}: missing {field}")
        if s.get("basis") not in BASES:
            errors.append(f"{sid}: basis must be one of {', '.join(sorted(BASES))}")
        elif s["basis"] != "Proposed" and str(s.get("source", "")).startswith("proposed:"):
            errors.append(f"{sid}: a proposed source needs basis Proposed")
        problem = source_problem(s.get("source"), project)
        if problem:
            errors.append(f"{sid}: {problem}")
        if not s.get("roles"):
            errors.append(f"{sid}: no roles")
        for r in s.get("roles") or []:
            if r not in roles:
                errors.append(f"{sid}: unknown role {r!r}")

        kind, frames = s.get("kind"), s.get("frames") or {}
        if kind not in EXPECTED:
            errors.append(f"{sid}: kind must be one of {', '.join(EXPECTED)}")
        if not frames:
            errors.append(f"{sid}: no platforms in frames")
        skipped = s.get("skipped_states") or {}
        for state, reason in skipped.items():
            if not has_text(reason):
                errors.append(f"{sid}: skipped state {state} needs a reason")
                continue
            target = re.search(r"moves to ([A-Z][A-Z0-9]*-\d+)", reason)
            if target and target[1] not in {x.get("id") for x in screens}:
                errors.append(f"{sid}: skipped state {state} moves to unknown screen {target[1]}")
        # With no shared frame, the ios and android frames must cover everything.
        full = FULL_PLATFORMS if "mobile" in frames else FULL_PLATFORMS | {"ios", "android"}
        for platform, states in frames.items():
            if platform not in PLATFORMS:
                errors.append(f"{sid}: unknown platform {platform!r}")
            if not states:
                errors.append(f"{sid}: {platform} lists no states")
            for state in states or {}:
                if base(state) not in STATES and not re.fullmatch(r"ST-[A-Z0-9_-]+", base(state)):
                    errors.append(f"{sid}: unknown state {state!r}")
            if platform in full:
                for state in EXPECTED.get(kind, []):
                    if state not in map(base, states or {}) and state not in skipped:
                        errors.append(f"{sid}: {platform} is missing state {state} "
                                      "(add it, or give a reason in skipped_states)")
        if any(p.startswith("web-") for p in frames) and "web" not in frames:
            errors.append(f"{sid}: has a smaller web size but no web frames")

    live = {s.get("id") for s in screens if active(s)}
    seen = set()
    for src in inv["sources"]:
        name = src.get("id") or "(source with no id)"
        if name in seen:
            errors.append(f"source {name}: listed twice")
        seen.add(name)
        problem = source_problem(src.get("where"), project)
        if problem:
            errors.append(f"source {name}: {problem}")
        targets = src.get("screens") or []
        for t in targets:
            if t not in ids:
                errors.append(f"source {name}: maps to unknown screen {t}")
        if not targets and not has_text(src.get("excluded")) and not has_text(src.get("gap")):
            errors.append(f"source {name}: maps to no screen. Add one, an excluded reason, or a gap ID")
        gap_ids = {g.get("id") for g in inv["gaps"]}
        if has_text(src.get("gap")) and src["gap"] not in gap_ids:
            errors.append(f"source {name}: unknown gap {src['gap']}")

    in_flow, role_flows = set(), set()
    for f in inv["flows"]:
        fid = f.get("id") or "(flow with no id)"
        role_flows.update(f.get("roles") or [])
        future = f.get("status") == "future"
        if not f.get("steps"):
            errors.append(f"flow {fid}: no steps")
        for step in f.get("steps") or []:
            if step not in ids:
                errors.append(f"flow {fid}: unknown screen {step}")
            elif future:
                continue
            elif step not in live:
                errors.append(f"flow {fid}: uses {step}, which is excluded or future")
            in_flow.add(step)
    for r in roles:
        if r not in role_flows:
            errors.append(f"role {r}: has no flow")
    for s in screens:
        if active(s) and s.get("id") not in in_flow and not has_text(s.get("no_flow")):
            errors.append(f"{s.get('id')}: is in no flow (add it to one, or give a no_flow reason)")
    return errors


def each_frame(inv):
    for s in inv["screens"]:
        if active(s):
            for platform, states in (s.get("frames") or {}).items():
                for state, ref in (states or {}).items():
                    yield s, platform, state, ref


def frame_checker(inv, design):
    """Return a function giving the problem with a recorded frame, or None."""
    if inv.get("output") == "html":
        def check(sid, state, ref):
            path = (design / ref.split("?")[0]).resolve()
            if design not in path.parents or not path.is_file():
                return f"file not found: {ref}"
            if sid not in path.name:
                return f"file name does not contain {sid}: {ref}"
            text = path.read_text(encoding="utf-8", errors="replace")
            if not re.search(r"""data-state\s*=\s*["'][^"']*(?<![\w.-])%s(?![\w.-])""" % re.escape(state), text):
                return f'no data-state="{state}" in {ref}'
            return None
        return check, None

    listing = design / "artboards.txt"
    if not listing.is_file():
        return None, "artboards.txt is missing: list the canvas's real frames and save their titles, one per line"
    titles = {t.strip() for t in listing.read_text(encoding="utf-8").splitlines() if t.strip()}

    def check(sid, state, ref):
        if ref.strip() not in titles:
            return f"frame is not on the canvas: {ref}"
        if not ref.startswith(sid + " ") or not re.search(r"(?<![\w.-])%s(?![\w.-])" % re.escape(state), ref):
            return f"frame title does not name {sid} and {state}: {ref}"
        return None
    return check, None


def check_frames(inv, design, final):
    errors, missing = [], {}
    recorded = [f for f in each_frame(inv) if has_text(f[3])]
    check, setup_problem = frame_checker(inv, design)
    if setup_problem and (final or recorded):
        errors.append(setup_problem)
    for s, platform, state, ref in each_frame(inv):
        if not has_text(ref):
            missing.setdefault(s["id"], []).append(f"{platform}/{state}")
            continue
        problem = check(s["id"], state, ref) if check else "not verified"
        if problem:
            missing.setdefault(s["id"], []).append(f"{platform}/{state}")
            if check:
                errors.append(f"{s['id']} {platform}/{state}: {problem}")
    return errors, missing


def check_files(inv, design):
    needed = FILES + (HTML_FILES if inv.get("output") == "html" else [])
    needed += [f"specs/{s['id']}.md" for s in inv["screens"] if s.get("status") == "approved"]
    return [f"missing or empty file: {n}" for n in needed
            if not (design / n).is_file() or not (design / n).stat().st_size]


def check_signoff(inv):
    errors = []
    for gate in ("inventory", "direction", "system"):
        if not has_text((inv.get("approvals") or {}).get(gate)):
            errors.append(f"approval not recorded: {gate}")
    for g in inv["gaps"]:
        if not has_text(g.get("answer")):
            errors.append(f"gap {g.get('id')}: not answered: {g.get('question')}")
    for s in inv["screens"]:
        if s.get("status") == "listed":
            errors.append(f"{s.get('id')}: not yet approved or excluded")
    return errors


def write_table(inv, design, missing):
    def cell(value):
        return str(value or "").replace("|", "\\|").replace("\n", " ")

    rows = ["# Screen inventory", "",
            "Generated from `inventory.json` by `check_coverage.py`. Don't edit by hand.", "",
            "| ID | Screen | Type | Platform | Roles | Module | Purpose | Source | Basis | States | Status |",
            "|" + "---|" * 11]
    for s in inv["screens"]:
        frames = s.get("frames") or {}
        total = sum(len(v or {}) for v in frames.values())
        done = total - len(missing.get(s.get("id"), []))
        status = s.get("status")
        if status == "approved":
            status = "Done" if total and done == total else f"Approved, {done}/{total} frames"
        elif status in ("excluded", "future"):
            status = f"{status}: {s.get('reason', '')}"
        states = dict.fromkeys(st for v in frames.values() for st in (v or {}))
        values = [s.get("id"), s.get("name"), s.get("type"), ", ".join(frames), ", ".join(s.get("roles") or []),
                  s.get("module"), s.get("purpose"), s.get("source"), s.get("basis"), " ".join(states), status]
        rows.append("| " + " | ".join(cell(v) for v in values) + " |")
    if inv["gaps"]:
        rows += ["", "## Gaps and questions", "", "| ID | Question | Suggestion | Answer |", "|---|---|---|---|"]
        rows += ["| " + " | ".join(cell(g.get(k)) for k in ("id", "question", "suggestion", "answer")) + " |"
                 for g in inv["gaps"]]
    left_out = [x for x in inv["sources"] if not x.get("screens")]
    if left_out:
        rows += ["", "## Sources with no screen", "", "| Source | Where | Reason |", "|---|---|---|"]
        rows += [f"| {cell(x.get('id'))} | {cell(x.get('where'))} | "
                 f"{cell(x.get('excluded') or 'gap ' + str(x.get('gap')))} |" for x in left_out]
    (design / "inventory.md").write_text("\n".join(rows) + "\n", encoding="utf-8")


def print_compact(inv, missing, status):
    print("\n| ID | Screen | Platform | Role | Basis | States |" + (" Status |" if status else ""))
    print("|---|---|---|---|---|---|" + ("---|" if status else ""))
    for s in inv["screens"]:
        if active(s):
            frames = s.get("frames") or {}
            states = dict.fromkeys(st for v in frames.values() for st in (v or {}))
            print("| " + " | ".join(str(v).replace("|", "\\|") for v in (
                s.get("id"), s.get("name"), ", ".join(frames), ", ".join(s.get("roles") or []),
                s.get("basis"), " ".join(states))) + " |"
                + (" Missing |" if status and s.get("id") in missing else " Done |" if status else ""))


def tally(values):
    counts = {}
    for v in values:
        counts[v] = counts.get(v, 0) + 1
    return ", ".join(f"{k} {n}" for k, n in counts.items()) or "none"


def load(path):
    inv = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(inv, dict):
        raise ValueError("the top level must be an object")
    for key in ("roles", "sources", "screens", "flows", "gaps"):
        inv.setdefault(key, [])
        if not isinstance(inv[key], list):
            raise ValueError(f"'{key}' must be a list")
        if key != "roles" and not all(isinstance(x, dict) for x in inv[key]):
            raise ValueError(f"every item in '{key}' must be an object")
    for s in inv["screens"]:
        frames = s.get("frames") or {}
        if not isinstance(frames, dict) or not all(isinstance(v, dict) for v in frames.values()):
            raise ValueError(f"{s.get('id')}: 'frames' must look like {{\"web\": {{\"DEF\": null}}}}")
    return inv


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("design_dir")
    p.add_argument("--stage", choices=["inventory", "progress", "final"], default="progress")
    p.add_argument("--project")
    p.add_argument("--write-table", action="store_true")
    p.add_argument("--compact", action="store_true")
    a = p.parse_args()
    design = Path(a.design_dir).resolve()
    project = Path(a.project).resolve() if a.project else design.parent
    try:
        inv = load(design / "inventory.json")
    except (OSError, ValueError) as e:
        print(f"Can't read {design / 'inventory.json'}: {e}")
        return 2

    errors = check_inventory(inv, project)
    if inv.get("output") not in ("canvas", "html", "figma"):
        errors.append("output must be canvas, html or figma")
    frame_errors, missing = check_frames(inv, design, a.stage == "final")
    if a.stage != "inventory":
        errors += frame_errors
    if a.stage == "final":
        errors += check_signoff(inv) + check_files(inv, design)
    if a.write_table:
        write_table(inv, design, missing)

    live = [s for s in inv["screens"] if active(s)]
    frames = list(each_frame(inv))
    left = sum(len(v) for v in missing.values())
    print(f"Stage: {a.stage}")
    print(f"Sources: {len(inv['sources'])} ({sum(1 for s in inv['sources'] if not s.get('screens'))} with no screen)")
    print(f"Screens: {len(live)} active, {len(inv['screens']) - len(live)} excluded or future")
    print(f"  by basis: {tally(s.get('basis') for s in live)}")
    print(f"Frames: {len(frames) - left} of {len(frames)} done")
    print(f"  by platform: {tally(platform for _, platform, _, _ in frames)}")
    for s in live:
        if s.get("proposed"):
            print(f"  proposed on {s.get('id')}: {', '.join(map(str, s['proposed']))}")
    open_gaps = [g for g in inv["gaps"] if not has_text(g.get("answer"))]
    if open_gaps:
        print(f"Open gaps: {len(open_gaps)}")
    if inv.get("output") == "canvas" and len(frames) > CANVAS_WARN:
        print(f"WARNING: {len(frames)} frames is close to or over the 512-file canvas limit. Group states or split.")
    if a.stage != "inventory" and missing:
        print("\nLeft to design:")
        for sid, items in missing.items():
            print(f"  {sid}: {', '.join(items)}")
    if a.compact:
        print_compact(inv, missing, a.stage != "inventory")
    if errors:
        print(f"\n{len(errors)} problem(s):")
        for e in errors:
            print(f"  - {e}")
    ok = not errors and not (a.stage == "final" and missing)
    print(f"\n{'PASS' if ok else 'FAIL'}: {a.stage} check")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
