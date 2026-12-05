import fitz
import json
import os

SRC_DIR = r"D:\生物化学复习"
WORK_DIR = r"D:\Biochem_App\work\agent3"

pdf_files = {
    "第13章 DNA的生物合成.pdf": "第13章 DNA的生物合成",
    "第14章 RNA生物合成.pdf": "第14章 RNA生物合成",
}

all_pages = {}

for fname, chapter in pdf_files.items():
    fpath = os.path.join(SRC_DIR, fname)
    doc = fitz.open(fpath)
    pages_text = []
    for i, page in enumerate(doc):
        text = page.get_text()
        pages_text.append({
            "page": i + 1,
            "text": text,
        })
    doc.close()
    all_pages[chapter] = {
        "file": fname,
        "total_pages": len(pages_text),
        "pages": pages_text,
    }
    # 保存中间文本
    out_txt = os.path.join(WORK_DIR, f"{chapter}_extracted.txt")
    with open(out_txt, "w", encoding="utf-8") as f:
        for p in pages_text:
            f.write(f"\n=== PAGE {p['page']} ===\n")
            f.write(p["text"])
    print(f"Extracted {fname}: {len(pages_text)} pages -> {out_txt}")

# 保存结构化中间JSON
out_json = os.path.join(WORK_DIR, "extracted_pages.json")
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(all_pages, f, ensure_ascii=False, indent=2)
print(f"Saved structured extraction to {out_json}")
