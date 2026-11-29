# -*- coding: utf-8 -*-
import re, json, os
RAW = "raw"
T = {"ch08":None,"ch09":None,"ch10":None,"ch11":None}
for k in T:
    txt = open(os.path.join(RAW,k+".md"), encoding="utf-8").read()
    parts = re.split(r"^## p(\d+)$", txt, flags=re.M)
    pages = {}
    for i in range(1,len(parts),2):
        pages[int(parts[i])] = parts[i+1]
    T[k] = pages
TERMS = ["果糖磷酸激酶","果糖二磷酸酶","磷酸烯醇式丙酮酸","UDP","分支酶","脱支酶","软脂酸","丙酰","HMG",
 "脂肪酸合成","磷脂","血浆脂蛋白","必需氨基酸","一碳","甲硫氨酸","四氢叶酸","联合脱氨","丙氨酸","谷氨酰胺",
 "高血氨","呼吸链","氧化磷酸化","底物水平磷酸化","磷酸肌酸","能荷","复合体","细胞色素","泛醌","辅酶Q",
 "肉碱脂酰转移酶","硫解","苹果酸","甘油-3-磷酸","激素敏感性","乙酰CoA","糖原贮积","酮症","生酮","糖异生"]
for t in TERMS:
    line=[]
    for k,pages in T.items():
        h=[p for p,x in pages.items() if t in x]
        if h: line.append("%s:%s"%(k,",".join(map(str,h[:9]))))
    if line: print(t,"|","; ".join(line))
