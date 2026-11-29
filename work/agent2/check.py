# -*- coding: utf-8 -*-
"""Strict audit of metabolism.json: mermaid grammar subset, quality, linkage."""
import json, re, sys

P = r"D:\Biochem_App\data\metabolism.json"
d = json.load(open(P, encoding="utf-8"))
cards = d["cards"]
by = {c["id"]: c for c in cards}
errs, warns = [], []

EDGE = re.compile(r'^([A-Za-z][A-Za-z0-9_]*)(?:\["[^"\n]*"\])?\s*(-->|-\.->|==>)\s*(?:\|[^|\n]*\|)?\s*([A-Za-z][A-Za-z0-9_]*)(?:\["[^"\n]*"\])?$')
SUB = re.compile(r'^subgraph\s+([A-Za-z][A-Za-z0-9_]*)(?:\["[^"\n]*"\])?$')

for c in cards:
    cid = c["id"]
    # front/back quality
    if not c["front"].rstrip().endswith(("？", "?")):
        warns.append("%s front not a question" % cid)
    if len(c["back"]) < 150:
        warns.append("%s back short (%d)" % (cid, len(c["back"])))
    if c["importance"] == "high" and len(c["back"]) < 250:
        warns.append("%s high-importance but thin" % cid)
    if "限速" in c["front"] + c["back"] and "限速" not in c["back"]:
        warns.append("%s mentions 限速 in front only" % cid)

    # mermaid grammar
    lines = [l.strip() for l in c["mermaid"].split("\n") if l.strip()]
    if not lines or not re.match(r"^graph\s+(LR|TD|RL|BT)$", lines[0]):
        errs.append("%s header bad" % cid)
        continue
    depth = 0
    edges = 0
    for ln in lines[1:]:
        if SUB.match(ln):
            depth += 1
            continue
        if ln == "end":
            depth -= 1
            if depth < 0:
                errs.append("%s stray end" % cid)
            continue
        if EDGE.match(ln):
            edges += 1
            continue
        errs.append("%s unparsed mermaid line: %r" % (cid, ln))
    if depth != 0:
        errs.append("%s subgraph not closed" % cid)
    if edges < 2:
        errs.append("%s too few edges" % cid)
    for ln in lines:
        if ln.count('"') % 2:
            errs.append("%s unbalanced quote: %r" % (cid, ln))

# linkage: no orphans, key pairs bidirectional
linked = set()
for c in cards:
    linked.update(c["related_ids"])
for c in cards:
    if c["id"] not in linked:
        errs.append("%s orphan (never referenced)" % c["id"])

PAIRS = [("met_11", "met_24"), ("met_13", "met_25"), ("met_27", "met_28"),
         ("met_33", "met_39"), ("met_34", "met_41"), ("met_37", "met_38"),
         ("met_22", "met_23"), ("met_47", "met_49")]
for a, b in PAIRS:
    if b not in by[a]["related_ids"] or a not in by[b]["related_ids"]:
        errs.append("pair not bidirectional: %s <-> %s" % (a, b))

# every chapter has at least one high card
ch = {}
for c in cards:
    ch.setdefault(c["chapter"], []).append(c["importance"])
for k, v in ch.items():
    if "high" not in v:
        errs.append("chapter without high card: " + k)

print("cards=%d tables=%d" % (len(cards), len(d["comparison_tables"])))
print("errors=%d warnings=%d" % (len(errs), len(warns)))
for e in errs:
    print("  E:", e)
for w in warns:
    print("  W:", w)
sys.exit(1 if errs else 0)
