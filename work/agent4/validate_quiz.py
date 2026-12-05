# -*- coding: utf-8 -*-
import json, sys, re, os
def validate(path):
    d=json.load(open(path,encoding="utf-8"))
    qs=d.get("questions")
    assert isinstance(qs,list), "no questions list"
    errs=[]
    seen=set()
    for i,q in enumerate(qs):
        for f in ["id","type","chapter","question","options","answer","explanation","source"]:
            if f not in q: errs.append("q[%d] missing %s"%(i,f))
        if q.get("id") in seen: errs.append("dup id "+q["id"])
        seen.add(q.get("id"))
        ans=str(q.get("answer","")).strip().upper()
        if ans and not re.match(r"^[A-F]+$",ans): errs.append("q %s bad answer %r"%(q.get("id"),ans))
        opts=q.get("options") or []
        if opts and ans:
            letters=set(o[0].upper() for o in opts if o)
            bad=[c for c in ans if c not in letters]
            if bad: errs.append("q %s answer %s has options not in list: %s"%(q.get("id"),ans,",".join(bad)))
    print("total questions:",len(qs))
    print("errors:",len(errs))
    for e in errs[:30]: print("  ",e)
    return 1 if errs else 0
if __name__=="__main__": sys.exit(validate(sys.argv[1]))