# -*- coding: utf-8 -*-
import os, json, time
import pymupdf
from PIL import Image
RAW = "D:/Biochem_App/raw_pdfs"
OUT = "D:/Biochem_App/work/agent4"
os.makedirs(OUT, exist_ok=True)
CESHI = os.path.join(RAW, "生物化学测试.pdf")
SHITI = os.path.join(RAW, "生物化学试题库2026.pdf")
def ocr_pages(path, dpi=170):
    reader = pymupdf.open(path)
    need = []
    for i, page in enumerate(reader):
        t = page.get_text("text").strip()
        if len(t) < 40: need.append(i)
    print("[" + os.path.basename(path) + "] pages " + str(len(reader)) + ", need OCR " + str(len(need)))
    if not need: return {}
    import easyocr
    ocr = easyocr.Reader(["ch_sim","en"], gpu=False, verbose=False)
    pages = {}
    for i in need:
        page = reader[i]
        pix = page.get_pixmap(dpi=dpi)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        ip = os.path.join(OUT, os.path.basename(path).replace(".pdf","") + "_p" + str(i) + ".png")
        img.save(ip)
        t0 = time.time()
        result = ocr.readtext(ip)
        items = result
        lines = []
        for it in items:
            if isinstance(it, (tuple, list)) and len(it) > 1:
                txt = str(it[1]).strip()
                if txt: lines.append(txt)
            elif isinstance(it, str):
                if it.strip(): lines.append(it.strip())
        pages[i] = chr(10).join(lines)
        print("  p" + str(i) + " OCR " + str(round(time.time()-t0,1)) + "s " + str(len(pages[i])) + " chars")
    return pages
for path, tag in [(CESHI,"ceshi"),(SHITI,"shiti")]:
    t0=time.time()
    ocrd = ocr_pages(path)
    out = os.path.join(OUT, tag + "_text.json")
    if os.path.exists(out):
        prev = json.load(open(out,encoding="utf-8"))
        for k,v in ocrd.items(): prev[str(k)]=v
        json.dump(prev, open(out,"w",encoding="utf-8"), ensure_ascii=False, indent=1)
    else:
        json.dump({str(k):v for k,v in ocrd.items()}, open(out,"w",encoding="utf-8"), ensure_ascii=False, indent=1)
    print("[" + tag + "] saved " + out + " in " + str(round(time.time()-t0)) + "s")