# -*- coding: utf-8 -*-
import json, os, re, sys, time, hashlib
APP="D:/Biochem_App"
OUT="D:/Biochem_App/work/agent4"
SRC="D:/生物化学复习"
def md5(p):
    if not os.path.exists(p): return None
    h=hashlib.md5(); h.update(open(p,"rb").read()); return h.hexdigest()[:10]
print("="*56)
print("生物化学复习冲刺 · 交付校验报告")
print("="*56)
# 1 quiz.json
q=os.path.join(APP,"data","quiz.json")
ok=os.path.exists(q)
total=0; chapters=[]
if ok:
    d=json.load(open(q,encoding="utf-8"))
    total=len(d.get("questions",[]))
    for x in d.get("questions",[]):
        if x.get("chapter"): chapters.append(x["chapter"])
    print("[1] quiz.json 合法:", ok, "· 题数:", total, "· 章节:", len(set(chapters)))
else:
    print("[1] quiz.json MISSING")
# 2 index.html
h=os.path.join(APP,"index.html")
ho=os.path.exists(h)
print("[2] index.html 存在:", ho, "· 大小:", (os.path.getsize(h) if ho else 0), "bytes")
# 3 源目录未改动 (MD5 对比 raw_pdfs 安全副本)
import glob
all_same=True; n_src=0
for s in sorted(glob.glob(os.path.join(SRC,"*.pdf"))):
    base=os.path.basename(s)
    r=os.path.join("D:/Biochem_App/raw_pdfs",base)
    if not os.path.exists(r):
        print("[3] MISSING copy for", base); all_same=False; continue
    if md5(s)!=md5(r):
        print("[3] CHANGED:", base); all_same=False
    n_src+=1
print("[3] 源目录 15 PDF 与 raw_pdfs 副本 MD5 对比:", "全部一致 (未改动)" if all_same else "存在差异!")
# 4 临时文件
tempfiles=[os.path.basename(f) for f in os.listdir(OUT) if f.endswith((".json",".py",".png",".html"))]
print("[4] 临时文件 (work/agent4):", len(tempfiles), "个")
for t in sorted(tempfiles): print("      -",t)
# 5 预览
print("-"*56)
print("[5] 本地预览命令:")
print("     cd D:/Biochem_App")
print("     python -m http.server 8000")
print("     浏览器打开 http://127.0.0.1:8000/index.html")
