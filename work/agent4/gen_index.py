# -*- coding: utf-8 -*-
import os
OUT="D:/Biochem_App/work/agent4"
part1=open(os.path.join(OUT,"index_part1.html"),encoding="utf-8").read()
part2=open(os.path.join(OUT,"index_part2.html"),encoding="utf-8").read()
nl=chr(10)
html=part1.replace("</body>", part2+nl+"</body>")
open("D:/Biochem_App/index.html","w",encoding="utf-8").write(html)
print("index.html written", len(html))
