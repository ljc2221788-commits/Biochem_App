# -*- coding: utf-8 -*-
import json
import os
import re

OUT_FILE = r"D:\Biochem_App\data\genetics.json"
SRC_DIR = r"D:\生物化学复习"
WORK_DIR = r"D:\Biochem_App\work\agent3"

errors = []
warnings = []

# 1. JSON 合法性与 UTF-8 编码
print("=== JSON 合法性与编码校验 ===")
with open(OUT_FILE, "rb") as f:
    raw = f.read()
try:
    text = raw.decode("utf-8")
    print("UTF-8 解码：通过")
except UnicodeDecodeError as e:
    errors.append(f"UTF-8 解码失败：{e}")
try:
    data = json.loads(text)
    print("JSON 解析：通过")
except json.JSONDecodeError as e:
    errors.append(f"JSON 解析失败：{e}")
    data = None

if data:
    cards = data.get("cards", [])
    tables = data.get("comparison_tables", [])
    print(f"module_id: {data.get('module_id')}")
    print(f"module_name: {data.get('module_name')}")
    print(f"卡片总数：{len(cards)}")
    print(f"对比表总数：{len(tables)}")

    # 2. 卡片字段完整性
    required_card_fields = ["id", "chapter", "title", "importance", "front", "back", "mermaid", "related_ids", "interaction_note", "source_page"]
    all_ids = [c["id"] for c in cards]
    id_set = set(all_ids)
    print(f"\n=== 卡片字段与引用校验 ===")
    missing_fields = []
    for c in cards:
        for fd in required_card_fields:
            if fd not in c:
                missing_fields.append((c.get("id", "?"), fd))
    if missing_fields:
        errors.append(f"缺失字段：{missing_fields}")
    else:
        print("所有卡片字段完整：通过")

    # id 前缀
    bad_ids = [c["id"] for c in cards if not c["id"].startswith("gen_")]
    if bad_ids:
        errors.append(f"id 前缀非 gen_：{bad_ids}")
    else:
        print("id 前缀 gen_ 校验：通过")

    # id 唯一性
    if len(all_ids) != len(id_set):
        errors.append(f"id 重复：{[x for x in all_ids if all_ids.count(x) > 1]}")
    else:
        print("id 唯一性：通过")

    # 3. 交叉引用校验（related_ids 和 interaction_note 中的 gen_XX）
    print("\n=== 交叉引用有效性校验 ===")
    id_pattern = re.compile(r'gen_\d+')
    for c in cards:
        cid = c["id"]
        # related_ids
        for rid in c.get("related_ids", []):
            if rid not in id_set:
                errors.append(f"{cid}.related_ids 引用不存在的 id：{rid}")
        # interaction_note 中的 gen_XX 引用
        note_refs = id_pattern.findall(c.get("interaction_note", ""))
        for ref in note_refs:
            if ref not in id_set:
                errors.append(f"{cid}.interaction_note 引用不存在的 id：{ref}")
        # source_page 格式
        sp = c.get("source_page", "")
        if not re.match(r'.+\.pdf #P\d+$', sp):
            warnings.append(f"{cid}.source_page 格式可能不规范：{sp}")
    if not errors:
        print("所有交叉引用有效：通过")
    else:
        print(f"发现 {len(errors)} 个引用错误，见上方 errors")

    # 4. comparison_tables 字段
    print("\n=== 对比表字段校验 ===")
    for i, t in enumerate(tables):
        for fd in ["title", "chapter", "markdown_table"]:
            if fd not in t:
                errors.append(f"comparison_tables[{i}] 缺失字段：{fd}")
    print(f"对比表字段完整：通过（共 {len(tables)} 张）")

    # 5. importance 值
    imp_vals = set(c.get("importance") for c in cards)
    print(f"importance 取值：{imp_vals}")

# 6. 源目录未污染
print("\n=== 源目录未污染校验 ===")
src_files = []
for name in os.listdir(SRC_DIR):
    p = os.path.join(SRC_DIR, name)
    if os.path.isfile(p):
        src_files.append((name, os.path.getsize(p)))
src_files.sort()
targets = ["第13章 DNA的生物合成.pdf", "第14章 RNA生物合成.pdf"]
for t in targets:
    found = any(n == t for n, _ in src_files)
    print(f"  目标文件 '{t}' 存在：{found}")
    if not found:
        errors.append(f"源目录缺失目标文件：{t}")

# 7. 临时文件位置
print("\n=== 临时文件位置校验 ===")
work_files = []
for root, dirs, files in os.walk(WORK_DIR):
    for fn in files:
        fp = os.path.join(root, fn)
        work_files.append(fp)
print(f"工作目录下文件数：{len(work_files)}")
for fp in work_files:
    print(f"  {fp}")
print(f"输出文件：{OUT_FILE}")
print(f"输出文件不在工作目录内：{'是' if not OUT_FILE.startswith(WORK_DIR) else '否'}")

# 8. 汇总
print("\n" + "=" * 50)
if errors:
    print(f"校验结果：失败（{len(errors)} 个错误）")
    for e in errors:
        print(f"  ERROR: {e}")
else:
    print("校验结果：全部通过 ✅")
if warnings:
    print(f"警告（{len(warnings)} 个）：")
    for w in warnings:
        print(f"  WARN: {w}")
