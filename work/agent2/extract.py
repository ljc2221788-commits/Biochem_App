# -*- coding: utf-8 -*-
"""Extract 4 metabolism PDFs -> paginated markdown + keyword page index."""
import os, re, json, glob, time, hashlib
import pymupdf

SRC = r"D:\生物化学复习"
WORK = r"D:\Biochem_App\work\agent2"
RAW = os.path.join(WORK, "raw")
os.makedirs(RAW, exist_ok=True)

TARGETS = {
    "ch08": ("第8章", "生物氧化"),
    "ch09": ("第9章", "糖代谢"),
    "ch10": ("第10章", "脂代谢"),
    "ch11": ("第11章", "氨基酸代谢"),
}

def resolve(prefix, kw):
    cands = [f for f in os.listdir(SRC) if f.lower().endswith(".pdf") and f.startswith(prefix) and kw in f]
    if not cands:
        raise SystemExit("NOT FOUND: %s %s" % (prefix, kw))
    return os.path.join(SRC, cands[0])

def snapshot():
    out = []
    for f in sorted(os.listdir(SRC)):
        p = os.path.join(SRC, f)
        if os.path.isfile(p):
            st = os.stat(p)
            out.append([f, st.st_size, int(st.st_mtime)])
    return out

t0 = time.time()
snap_before = snapshot()
index = {}
meta = {}
pages_by_ch = {}

for key, (pre, kw) in TARGETS.items():
    path = resolve(pre, kw)
    name = os.path.basename(path)
    doc = pymupdf.open(path)
    lines = ["# %s" % name, ""]
    for i, page in enumerate(doc):
        txt = page.get_text("text")
        txt = re.sub(r"[ \t]+", " ", txt)
        txt = re.sub(r"\n{3,}", "\n\n", txt).strip()
        lines.append("## p%d" % (i + 1))
        lines.append(txt)
        lines.append("")
        pages_by_ch.setdefault(key, []).append(txt)
    doc.close()
    with open(os.path.join(RAW, key + ".md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    meta[key] = {"file": name, "pages": len(pages_by_ch[key])}

TERMS = ["鱼藤酮","阿米妥","抗霉素","氰化","叠氮","寡霉素","解偶联","二硝基苯酚","化学渗透","ATP合酶","P/O",
         "穿梭","糖酵解","磷酸果糖激酶","己糖激酶","葡萄糖激酶","丙酮酸激酶","丙酮酸脱氢酶","三羧酸","柠檬酸合酶",
         "异柠檬酸脱氢酶","酮戊二酸脱氢酶","磷酸戊糖","6-磷酸葡萄糖脱氢酶","糖异生","丙酮酸羧化酶","羧激酶",
         "二磷酸酶","6-磷酸酶","糖原合酶","磷酸化酶","脂蛋白","肉碱","脂酰CoA","β-氧化","酮体","乙酰CoA羧化酶",
         "脂肪酸合成酶","胆固醇","转氨酶","谷氨酸脱氢酶","尿素","氨甲酰磷酸","鸟氨酸","一碳单位","四氢叶酸",
         "腺苷甲硫氨酸","生糖"]

for key, pages in pages_by_ch.items():
    for t in TERMS:
        hits = [i + 1 for i, p in enumerate(pages) if t in p]
        if hits:
            index.setdefault(t, {})[key] = hits

with open(os.path.join(WORK, "index.json"), "w", encoding="utf-8") as fh:
    json.dump({"meta": meta, "terms": index, "snapshot": snap_before}, fh, ensure_ascii=False, indent=1)

print("TIME %.1fs" % (time.time() - t0))
for k, v in meta.items():
    print(k, v["file"], "pages=", v["pages"])
print("--- index (term: ch:p1,p2) ---")
for t, d in index.items():
    print(t, "|", "; ".join("%s:%s" % (k, ",".join(map(str, v[:8]))) for k, v in d.items()))
