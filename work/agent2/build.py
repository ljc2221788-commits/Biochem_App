# -*- coding: utf-8 -*-
"""Assemble + validate metabolism.json (UTF-8, no BOM)."""
import json, os, re, sys, time

WORK = r"D:\Biochem_App\work\agent2"
DATA = r"D:\Biochem_App\data"
SRC = r"D:\生物化学复习"
OUT = os.path.join(DATA, "metabolism.json")
PARTS = ["cards_ch08.json", "cards_ch09.json", "cards_ch10.json", "cards_ch11.json", "cards_hub_tables.json"]
REQUIRED = ["id", "chapter", "title", "importance", "front", "back", "mermaid",
            "related_ids", "interaction_note", "source_page"]

t0 = time.time()
snap = json.load(open(os.path.join(WORK, "index.json"), encoding="utf-8"))["snapshot"]
meta = json.load(open(os.path.join(WORK, "index.json"), encoding="utf-8"))["meta"]
pages = {v["file"]: v["pages"] for v in meta.values()}

cards, tables = [], []
for p in PARTS:
    d = json.load(open(os.path.join(WORK, p), encoding="utf-8"))
    cards += d.get("cards", [])
    tables += d.get("comparison_tables", [])

doc = {
    "module_id": "metabolism",
    "module_name": "动态代谢与生物氧化（第8-11章）",
    "cards": cards,
    "comparison_tables": tables,
}

errs = []

# 1. ids
ids = [c["id"] for c in cards]
if len(set(ids)) != len(ids):
    errs.append("duplicate ids")
for c in cards:
    if not re.fullmatch(r"met_\d{2}", c["id"]):
        errs.append("bad id: " + c["id"])
nums = sorted(int(i.split("_")[1]) for i in ids)
if nums != list(range(1, len(nums) + 1)):
    errs.append("id sequence broken: %s" % nums)

idset = set(ids)
for c in cards:
    for f in REQUIRED:
        if f not in c or (f != "mermaid" and not str(c.get(f, "")).strip()):
            errs.append("%s missing %s" % (c.get("id"), f))
    if c.get("importance") not in ("high", "medium", "low"):
        errs.append("%s bad importance" % c["id"])
    if c.get("id") in c.get("related_ids", []):
        errs.append("%s self-reference" % c["id"])
    for r in c.get("related_ids", []):
        if r not in idset:
            errs.append("%s -> missing %s" % (c["id"], r))
    if not 1 <= len(c.get("related_ids", [])) <= 4:
        errs.append("%s related count %d" % (c["id"], len(c.get("related_ids", []))))
    if c.get("mermaid"):
        m = c["mermaid"]
        if not m.startswith("graph "):
            errs.append("%s mermaid must start with graph" % c["id"])
        for a, b in (("[", "]"), ("(", ")"), ("{", "}")):
            if m.count(a) != m.count(b):
                errs.append("%s mermaid unbalanced %s%s" % (c["id"], a, b))
        if "-->" in m and m.count("|") % 2:
            errs.append("%s mermaid odd pipe count" % c["id"])
    sp = c["source_page"]
    if "#P" not in sp:
        errs.append("%s bad source_page" % c["id"])
    else:
        fn, pg = sp.rsplit("#P", 1)
        fn, pg = fn.strip(), pg.strip()
        if fn not in pages:
            errs.append("%s unknown file %s" % (c["id"], fn))
        elif not pg.isdigit() or not 1 <= int(pg) <= pages[fn]:
            errs.append("%s page out of range %s" % (c["id"], sp))

# 2. tables
for t in tables:
    for f in ("title", "chapter", "markdown_table"):
        if not t.get(f):
            errs.append("table missing %s: %s" % (f, t.get("title")))
    rows = [r for r in t["markdown_table"].split("\n") if r.strip()]
    if len(rows) < 4:
        errs.append("table too short: " + t["title"])
    cols = [len([x for x in r.strip().strip("|").split("|")]) for r in rows]
    if len(set(cols)) != 1:
        errs.append("table column mismatch %s -> %s" % (t["title"], cols))

# 3. write
os.makedirs(DATA, exist_ok=True)
with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    json.dump(doc, fh, ensure_ascii=False, indent=2)

# 4. re-read + integrity
raw = open(OUT, "rb").read()
if raw.startswith(b"\xef\xbb\xbf"):
    errs.append("BOM found")
back = json.loads(raw.decode("utf-8"))
if len(back["cards"]) != len(cards):
    errs.append("roundtrip card count mismatch")

cur = []
for f in sorted(os.listdir(SRC)):
    p = os.path.join(SRC, f)
    if os.path.isfile(p):
        st = os.stat(p)
        cur.append([f, st.st_size, int(st.st_mtime)])
if cur != snap:
    errs.append("SOURCE DIR MODIFIED")

with_m = sum(1 for c in cards if c.get("mermaid"))
by_imp = {}
for c in cards:
    by_imp[c["importance"]] = by_imp.get(c["importance"], 0) + 1
by_ch = {}
for c in cards:
    by_ch[c["chapter"]] = by_ch.get(c["chapter"], 0) + 1

print("cards=%d tables=%d mermaid=%d" % (len(cards), len(tables), with_m))
print("importance:", by_imp)
for k, v in by_ch.items():
    print("  %-32s %d" % (k, v))
print("bytes=%d  elapsed=%.1fs" % (len(raw), time.time() - t0))
if errs:
    print("VALIDATION FAILED (%d)" % len(errs))
    for e in errs[:30]:
        print("  !", e)
    sys.exit(1)
print("VALIDATION PASSED: strict UTF-8 JSON, ids/refs/pages/tables OK, source dir untouched")
