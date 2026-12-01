#!/usr/bin/env python3
"""Render the Mermaid diagrams and arrow tables from methods/paper-2-model-edges.yaml.

Usage (from repo root):  python3 methods/tools/render_paper2_models.py
Rewrites only the regions between <!-- BEGIN:<name> --> and <!-- END:<name> --> in
methods/paper-2-causal-models.md and methods/paper-2-evidence-register.md. Needs PyYAML.
No numbers are produced: arrows carry a status, never a strength.
"""
import re, pathlib, yaml

HERE = pathlib.Path(__file__).resolve().parent.parent
D = yaml.safe_load((HERE / "paper-2-model-edges.yaml").read_text())

SHAPE = {
    "signal": ('(["', '"])'),       # stadium
    "credential": ('{{"', '"}}'),  # hexagon
    "constraint": ('["', '"]'),     # rectangle
    "process": ('[/"', '"/]'),      # parallelogram
    "offer": ('>"', '"]'),          # flag
    "outcome": ('[["', '"]]'),      # double-bordered box
}
CLASSDEF = """    classDef signal fill:#d9f2d9,stroke:#2e7d32,color:#000
    classDef credential fill:#e3e3f7,stroke:#3949ab,color:#000
    classDef constraint fill:#fde2cf,stroke:#bf5b04,color:#000
    classDef process fill:#f2f2f2,stroke:#616161,stroke-dasharray:4 3,color:#000
    classDef offer fill:#fff6c2,stroke:#8d6e00,color:#000
    classDef outcome fill:#ffffff,stroke:#000,stroke-width:3px,color:#000"""


def short(status, fictional):
    return {
        "design": "design",
        "supported-by-interview": "interview (FICTIONAL)" if fictional else "interview",
        "supported-by-public-literature": "public lit.",
        "disputed": "DISPUTED",
        "unknown": "unknown",
    }[status]


def mermaid(model):
    arrows = [a for a in D["arrows"] if a["model"] == model]
    used = []
    for a in arrows:
        for n in (a["from"], a["to"]):
            if n not in used:
                used.append(n)
    out = ["```mermaid", "flowchart LR"]
    for n in used:
        nd = D["nodes"][n]
        o, c = SHAPE[nd["cat"]]
        out.append(f"    {n}{o}{n}: {nd['label']}{c}:::{nd['cat']}")
    styles = []
    for i, a in enumerate(arrows):
        lab = f"{a['id']} · {short(a['status'], a.get('fictional'))}"
        if a["status"] == "design":
            out.append(f'    {a["from"]} ==>|"{lab}"| {a["to"]}')
        elif a["status"] in ("disputed", "unknown"):
            out.append(f'    {a["from"]} -.->|"{lab}"| {a["to"]}')
            colour = "#c62828" if a["status"] == "disputed" else "#9e9e9e"
            styles.append(f"    linkStyle {i} stroke:{colour},stroke-width:2px")
        else:
            out.append(f'    {a["from"]} -->|"{lab}"| {a["to"]}')
    out.append(CLASSDEF)
    out += styles
    out.append("```")
    return "\n".join(out)


def table(model=None):
    rows = ["| Arrow | From → To | Status | Evidence items | Disputed by / note |",
            "|---|---|---|---|---|"]
    for a in D["arrows"]:
        if model and a["model"] != model:
            continue
        st = a["status"] + (" (FICTIONAL)" if a.get("fictional") else "")
        ev = ", ".join(a.get("evidence") or []) or "—"
        note = " ".join(x for x in [a.get("disputed_by", ""), a.get("note", "")] if x) or "—"
        rows.append(f"| {a['id']} | `{a['from']}` → `{a['to']}` | {st} | {ev} | {note} |")
    return "\n".join(rows)


def evidence_table():
    rows = ["| Item | Type | Source | What it shows (no magnitudes transcribed) |", "|---|---|---|---|"]
    for k, v in D["evidence_items"].items():
        rows.append(f"| {k} | {v['type']} | {v['ref']} | {v['claim']} |")
    return "\n".join(rows)


def nodes_table():
    rows = ["| Node | Category | Meaning |", "|---|---|---|"]
    for k, v in D["nodes"].items():
        rows.append(f"| `{k}` | {v['cat']} | {v['label']} |")
    return "\n".join(rows)


BLOCKS = {
    "modelA": lambda: mermaid("A"),
    "modelB": lambda: mermaid("B"),
    "arrowsA": lambda: table("A"),
    "arrowsB": lambda: table("B"),
    "arrows": lambda: table(),
    "evidence": evidence_table,
    "nodes": nodes_table,
}

for fname in ("paper-2-causal-models.md", "paper-2-evidence-register.md"):
    p = HERE / fname
    if not p.exists():
        continue
    txt = p.read_text()
    for name, fn in BLOCKS.items():
        pat = re.compile(rf"(<!-- BEGIN:{name} -->\n).*?(<!-- END:{name} -->)", re.S)
        txt = pat.sub(lambda m: m.group(1) + fn() + "\n" + m.group(2), txt)
    p.write_text(txt)
    print("rendered", fname)
