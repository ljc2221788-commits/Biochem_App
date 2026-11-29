# -*- coding: utf-8 -*-
import re,os
for k in ["ch08","ch09","ch10","ch11"]:
    txt=open("raw/%s.md"%k,encoding="utf-8").read()
    parts=re.split(r"^## p(\d+)$",txt,flags=re.M)
    print("=====",k)
    out=[]
    for i in range(1,len(parts),2):
        body=" ".join(parts[i+1].split())
        out.append("p%s:%s"%(parts[i],body[:45]))
    print(" || ".join(out))
