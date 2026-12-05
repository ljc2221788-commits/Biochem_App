# -*- coding: utf-8 -*-
import os, json, time
import pymupdf
from PIL import Image
RAW = "D:/Biochem_App/raw_pdfs"
OUT = "D:/Biochem_App/work/agent4"
os.makedirs(OUT, exist_ok=True)
XITI = os.path.join(RAW, "生物化学2026习题课-代谢.pdf")
CESHI = os.path.join(RAW, "生物化学测试.pdf")
SHITI = os.path.join(RAW, "生物化学试题库2026.pdf")
def text_of_pdf(path, dpi=170, ocr_threshold=40):
    reader = pymupdf.open(path)
    pages = {}
    need_ocr = []
    for i, page in enumerate(reader):
        t = page.get_text("text").strip()
        pages[i] = t
        if len(t) < ocr_threshold:
            need_ocr.append(i)
    print("[" + os.path.basename(path) + "] pages " + str(len(reader)) + ", need OCR " + str(len(need_ocr)))
    if need_ocr:
        reader.close()
        import easyocr
        ocr = easyocr.Reader(["ch_sim","en"], gpu=False, verbose=False)
        reader = pymupdf.open(path)
        for i in need_ocr:
            page = reader[i]
            pix = page.get_pixmap(dpi=dpi)
            img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            ip = os.path.join(OUT, os.path.basename(path).replace(".pdf","") + "_p" + str(i) + ".png")
            img.save(ip)
            t0 = time.time()
            result = ocr.readtext(ip)
                    items = result[1] if (isinstance(result, tuple) and len(result)>=2 and not (isinstance(result[0], (list,tuple)))) else result
        lines = [str(it[1]).strip() for it in items if isinstance(it,(tuple,list)) and len(it)>1 and str(it[1]).strip()]
            pages[i] = chr(10).join(lines)
            print("  p" + str(i) + " OCR " + str(round(time.time()-t0,1)) + "s " + str(len(pages[i])) + " chars")
    return pages
for path, tag in [(XITI,"xiti"),(CESHI,"ceshi"),(SHITI,"shiti")]:
    t0=time.time()
    pages = text_of_pdf(path)
    out = os.path.join(OUT, tag + "_text.json")
    json.dump({str(k):v for k,v in pages.items()}, open(out,"w",encoding="utf-8"), ensure_ascii=False, indent=1)
    print("[" + tag + "] saved " + out + " in " + str(round(time.time()-t0)) + "s")