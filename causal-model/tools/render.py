#!/usr/bin/env python3
"""Regenerate the tables and diagrams in causal-model/ from nodes.tsv and edge-register.tsv.

Run from anywhere:  python3 causal-model/tools/render.py
Uses only the standard library. It rewrites the text between
<!-- BEGIN:name --> and <!-- END:name --> markers and touches nothing else.
"""
import csv
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

CLASS_WORDS = {
    "applicant_changeable": "Applicant can change",
    "held_credential": "Credential already held",
    "employer_controlled": "Employer controls",
    "context": "Context",
    "intermediate": "Intermediate step",
    "outcome": "Outcome",
    "intervention": "Intervention",
    "unobserved": "Not observed",
    "main_example": "Example node on main",
}
SHAPE_WORDS = {"round": "Rounded", "box": "Rectangle", "hex": "Hexagon", "slant": "Slanted",
               "pill": "Pill", "double": "Double-edged box", "none": "Not drawn"}
SHAPES = {"round": '("{}")', "box": '["{}"]', "hex": '{{{{"{}"}}}}', "slant": '[/"{}"/]',
          "pill": '(["{}"])', "double": '[["{}"]]'}


def read(name):
    with open(ROOT / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def node_table(nodes):
    out = ["| Node | Thing | Class | Shape |", "|---|---|---|---|"]
    for n in nodes:
        if n["class"] == "main_example":
            continue
        out.append(f"| `{n['node']}` | {n['meaning']} | {CLASS_WORDS[n['class']]} | {SHAPE_WORDS[n['shape']]} |")
    return "\n".join(out)


def mermaid(nodes, edges, model):
    by = {n["node"]: n for n in nodes}
    use = [e for e in edges if e["models"] in ("both", model)]
    lines, seen = ["```mermaid", "flowchart LR"], set()

    def ref(name):
        if name in seen:
            return name
        seen.add(name)
        n = by[name]
        return name + SHAPES[n["shape"]].format(n["label"])

    for e in use:
        if by[e["from"]]["shape"] == "none" or by[e["to"]]["shape"] == "none":
            continue
        lines.append(f"  {ref(e['from'])} --> {ref(e['to'])}")
    lines.append("```")
    return "\n".join(lines)


def edge_table(edges, which, extra=False):
    out = ["| Edge | From → To | Status | Conditions | What would settle or change it |", "|---|---|---|---|---|"]
    for e in edges:
        if e["models"] != which:
            continue
        out.append(f"| {e['edge_id']} | `{e['from']}` → `{e['to']}` | `{e['status']}` | {e['conditions']} | {e['test']} |")
    return "\n".join(out)


def xwalk_nodes(nodes):
    out = ["| Old code | Node name now | Note |", "|---|---|---|"]
    for n in nodes:
        note = ""
        if n["node"] in ("prior_relevant_experience", "invite", "evidence_noticed"):
            note = "Name taken from `main`"
        if n["class"] == "main_example":
            note = "On `main` only. No counterpart in this branch's models at this step"
        if n["node"] == "non_qualification_cues":
            note = "Was described inside D9, with no node code. No counterpart on `main`"
        if n["was"].startswith("(new"):
            note = "Added after the recode. No old code"
        out.append(f"| {n['was']} | `{n['node']}` | {note} |")
    return "\n".join(out)


def xwalk_edges(edges):
    out = ["| Old code | Edge now | From → To | Models |", "|---|---|---|---|"]
    for e in edges:
        out.append(f"| {e['was']} | {e['edge_id']} | `{e['from']}` → `{e['to']}` | {e['models']} |")
    return "\n".join(out)


def fill(path, blocks):
    text = (ROOT / path).read_text(encoding="utf-8")
    for name, body in blocks.items():
        pat = re.compile(rf"(<!-- BEGIN:{name} -->\n).*?(\n<!-- END:{name} -->)", re.S)
        if not pat.search(text):
            sys.exit(f"marker {name} missing in {path}")
        text = pat.sub(lambda m: m.group(1) + body + m.group(2), text)
    (ROOT / path).write_text(text, encoding="utf-8")


def main():
    nodes, edges = read("nodes.tsv"), read("edge-register.tsv")
    names = {n["node"] for n in nodes}
    ids = [e["edge_id"] for e in edges]
    assert len(ids) == len(set(ids)), "duplicate edge id"
    for e in edges:
        assert e["from"] in names and e["to"] in names, f"unknown node in {e['edge_id']}"
    fill("causal-diagrams.md", {
        "nodes": node_table(nodes),
        "model-a": mermaid(nodes, edges, "A"),
        "model-b": mermaid(nodes, edges, "B"),
    })
    fill("evidence-register.md", {
        "edges-main": edge_table(edges, "main_example"),
        "edges-both": edge_table(edges, "both"),
        "edges-a": edge_table(edges, "A"),
        "edges-b": edge_table(edges, "B"),
        "edges-neither": edge_table(edges, "neither"),
    })
    fill("code-crosswalk.md", {"xwalk-nodes": xwalk_nodes(nodes), "xwalk-edges": xwalk_edges(edges)})
    print(f"rendered {len(nodes)} nodes, {len(edges)} edges")


if __name__ == "__main__":
    main()
