import re
txt=open("raw/ch10.md",encoding="utf-8").read()
parts=re.split(r"^## p(\d+)$",txt,flags=re.M)
pages={int(parts[i]):parts[i+1] for i in range(1,len(parts),2)}
for p in (44,):
    print("=== p%d"%p); print(" ".join(pages[p].split())[:900])
print("=== ch10 胆固醇 pages:", [p for p,t in pages.items() if "胆固醇" in t])
for p in [p for p,t in pages.items() if "胆固醇" in t]:
    print("--p%d:"%p, " ".join(pages[p].split())[:200])
