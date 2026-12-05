# -*- coding: utf-8 -*-
import json, os, re, sys, unicodedata
OUT = "D:/Biochem_App/work/agent4"
DATA = "D:/Biochem_App/data"

def norm(s):
    s = unicodedata.normalize("NFKC", s or "")
    s = re.sub(r"\s+", "", s)
    return s

def load(p):
    if not os.path.exists(p): return []
    d = json.load(open(p, encoding="utf-8"))
    return d.get("questions", d if isinstance(d, list) else [])

seen = {}
order = []
counts = {}
for f in ["xiti_quiz.json","quiz2.json","quiz3.json"]:
    p = os.path.join(OUT, f)
    qs = load(p)
    counts[f] = 0
    for q in qs:
        key = norm(q.get("question",""))[:40]
        if key in seen: continue
        seen[key] = 1
        q["id"] = "q_%03d" % (len(order)+1)
        q.setdefault("type","choice")
        for fld in ["id","type","chapter","question","options","answer","explanation","source"]:
            q.setdefault(fld, "" if fld!="options" else [])
        order.append(q)
        counts[f]+=1

out = {"meta":{"total":len(order),"by_source":counts,
  "note":"3 PDF 题库合并去重 + 手工整理；source 标注来源文件"},
 "questions":order}
json.dump(out, open(os.path.join(DATA,"quiz.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(out, open(os.path.join(OUT,"quiz.json"),"w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("TOTAL", len(order))
print("BY SOURCE", counts)