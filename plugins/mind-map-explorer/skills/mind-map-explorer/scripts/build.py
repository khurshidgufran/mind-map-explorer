#!/usr/bin/env python3
"""Build an interactive mind map page from a JSON spec.

Author: Gufran Khurshid

Usage: python3 build.py spec.json out.html

Checks the spec, fills assets/template.html and writes one self-contained
HTML page (d3 loads from cdnjs). Exits non-zero with a list of problems if
the spec is invalid.
"""
import html
import json
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "template.html"

# Light / dark colour pairs used when a branch gives no colour.
PALETTE = [
    ("#2f6fb5", "#7db3ec"),  # blue
    ("#1d8a52", "#5fd394"),  # green
    ("#6c55c9", "#b3a4f5"),  # purple
    ("#a66d00", "#e9c060"),  # amber
    ("#b83f6b", "#f29abb"),  # pink
    ("#0f7c86", "#5fd0d9"),  # teal
]
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
SLUG = re.compile(r"^[a-z][a-z0-9-]{0,23}$")


def fail(problems):
    print("Spec problems:", file=sys.stderr)
    for p in problems:
        print(" -", p, file=sys.stderr)
    sys.exit(1)


def check_node(node, path, problems, counter, depth):
    if not isinstance(node, dict):
        problems.append(f"{path}: node must be an object")
        return
    counter[0] += 1
    where = f"{path} › {node.get('n', '?')}"
    for key in ("e", "n", "t"):
        if not isinstance(node.get(key), str) or not node[key].strip():
            problems.append(f"{where}: missing '{key}' (text)")
    if isinstance(node.get("n"), str) and len(node["n"]) > 40:
        problems.append(f"{where}: name is {len(node['n'])} characters, keep it to 40 or fewer")
    if "x" in node and not isinstance(node["x"], str):
        problems.append(f"{where}: 'x' (detail) must be text")
    if "p" in node and not (isinstance(node["p"], dict) and all(isinstance(v, (str, int, float)) for v in node["p"].values())):
        problems.append(f"{where}: 'p' (properties) must be an object of short text values")
    kids = node.get("c")
    if kids is None:
        return
    if not isinstance(kids, list) or not kids:
        problems.append(f"{where}: 'c' must be a non-empty list, or left out for a leaf")
        return
    names = [k.get("n") for k in kids if isinstance(k, dict)]
    dupes = {n for n in names if names.count(n) > 1}
    if dupes:
        problems.append(f"{where}: duplicate child names {sorted(dupes)}")
    if depth >= 6:
        problems.append(f"{where}: deeper than 6 levels; flatten the outline")
        return
    for k in kids:
        check_node(k, where, problems, counter, depth + 1)


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    problems = []

    for key in ("title", "heading", "topic", "root", "branches"):
        if key not in spec:
            problems.append(f"missing top-level '{key}'")
    if problems:
        fail(problems)

    branches = spec["branches"]
    if not isinstance(branches, list) or not 2 <= len(branches) <= 6:
        problems.append("'branches' must list 2 to 6 branches")
        fail(problems)

    seen = set()
    counter = [1]
    root = spec["root"]
    for key in ("e", "n", "t"):
        if not isinstance(root.get(key), str) or not root[key].strip():
            problems.append(f"root: missing '{key}'")
    for i, b in enumerate(branches):
        k = b.get("k", "")
        if not SLUG.match(k or ""):
            problems.append(f"branch {i}: 'k' must be a short lowercase slug, got {k!r}")
        if k in seen:
            problems.append(f"branch {i}: duplicate key {k!r}")
        seen.add(k)
        for key in ("label", "e"):
            if not isinstance(b.get(key), str) or not b[key].strip():
                problems.append(f"branch {k}: missing '{key}'")
        col = b.get("color")
        if col is not None and not (isinstance(col, list) and len(col) == 2 and all(isinstance(c, str) and HEX.match(c) for c in col)):
            problems.append(f"branch {k}: 'color' must be [\"#light\", \"#dark\"] hex pair")
        if b.get("side") not in (None, "left", "right"):
            problems.append(f"branch {k}: 'side' must be 'left' or 'right'")
        if "node" not in b:
            problems.append(f"branch {k}: missing 'node'")
        else:
            check_node(b["node"], "root", problems, counter, 1)
    if problems:
        fail(problems)

    # Fill defaults: colours from the palette, sides alternating right/left.
    for i, b in enumerate(branches):
        b.setdefault("color", list(PALETTE[i % len(PALETTE)]))
        b.setdefault("side", "right" if i % 2 == 0 else "left")
        b["node"]["k"] = b["k"]

    store_key = spec.get("storeKey") or re.sub(r"[^a-z0-9]+", "-", spec["title"].lower()).strip("-") or "mind-map"
    angles = spec.get("angles") or "specific examples, causes and effects, key people, real-world context, common misconceptions, or interpretations"
    data = dict(root)
    data["c"] = [b["node"] for b in branches]
    cfg = {
        "topic": spec["topic"],
        "angles": angles,
        "storeKey": "mindmap-" + store_key,
        "branches": [{"k": b["k"], "label": b["label"], "e": b["e"], "side": b["side"]} for b in branches],
        "data": data,
    }
    cfg_json = json.dumps(cfg, ensure_ascii=False).replace("<", "\\u003c")

    esc = lambda t: html.escape(str(t), quote=True)
    branch_vars = ";".join(f"--{b['k']}:light-dark({b['color'][0]},{b['color'][1]})" for b in branches)
    buttons = "\n".join(
        f'<button id="f-{b["k"]}" data-f="{b["k"]}" aria-pressed="false">{esc(b["e"])} {esc(b["label"])}</button>'
        for b in branches
    )
    search = spec.get("search") or (
        f"An interactive mind map of {spec['topic']}. Branches expand and collapse, filter buttons isolate one branch, "
        "and a docked details panel shows each node's properties and description. Tapping the sparkle on a node asks "
        "Claude to grow new child nodes, and a question box asks Claude about any node."
    )

    out = TEMPLATE.read_text(encoding="utf-8")
    for ph, val in {
        "{{TITLE}}": esc(spec["title"]),
        "{{SEARCH}}": esc(search)[:600],
        "{{HEADING}}": esc(spec["heading"]),
        "{{ARIA}}": esc("Mind map of " + spec["title"]),
        "{{BRANCH_VARS}}": branch_vars,
        "{{FILTER_BUTTONS}}": buttons,
        "{{CONFIG}}": cfg_json,
    }.items():
        if ph not in out:
            fail([f"template is missing placeholder {ph}"])
        out = out.replace(ph, val)
    Path(sys.argv[2]).write_text(out, encoding="utf-8")
    print(f"Wrote {sys.argv[2]}: {counter[0]} nodes in {len(branches)} branches.")


if __name__ == "__main__":
    main()
