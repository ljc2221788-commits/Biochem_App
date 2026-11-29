# -*- coding: utf-8 -*-
import json
import os

WORK_DIR = r"D:\Biochem_App\work\agent3"
OUT_DIR = r"D:\Biochem_App\data"
OUT_FILE = os.path.join(OUT_DIR, "genetics.json")

F13 = "第13章 DNA的生物合成.pdf"
F14 = "第14章 RNA生物合成.pdf"
C13 = "第13章 DNA的生物合成"
C14 = "第14章 RNA生物合成"

def sp(file, page):
    return f"{file} #P{page}"

cards = []

# ================= 第13章 DNA 复制 =================

cards.append({
    "id": "gen_01",
    "chapter": C13,
    "title": "DNA半保留复制（Meselson–Stahl实验）",
    "importance": "high",
    "front": "DNA复制采用何种方式？请简述Meselson & Stahl（1958）用 ¹⁵N/¹⁴N 标记实验如何证明半保留复制。",
    "back": "DNA复制为**半保留复制**（基于Watson-Crick模型）。\n\nMeselson–Stahl实验：将大肠杆菌在 ¹⁵NH₄Cl 中培养至重标记，再转入 ¹⁴N 介质逐代培养，离心梯度观察子代DNA：\n- 第一代：全部为中间密度（¹⁵N-¹⁴N 杂合双链）\n- 第二代：出现轻轻（¹⁴N-¹⁴N）和中重两种带，比例接近 1:1\n\n说明子代DNA双链中**一条来自亲代，另一条以亲代链为模板新合成**。\n\n意义：保证遗传信息在亲代与子代传递中的基本一致性，是物种稳定性的分子学基础；同时不排除普遍存在的遗传变异性。",
    "mermaid": None,
    "related_ids": ["gen_05"],
    "interaction_note": "半保留描述“每个子代分子保留一条亲代链”的链来源模式；半不连续（gen_05）描述“两条新链合成方式不同（前导连续/后随断续）”。两者同属DNA复制的不同维度，互不矛盾。",
    "source_page": sp(F13, 3),
})

cards.append({
    "id": "gen_02",
    "chapter": C13,
    "title": "DNA复制定义、起始点与方向",
    "importance": "high",
    "front": "DNA复制的定义是什么？复制从何处开始？新链合成方向为何？",
    "back": "DNA复制：亲代DNA双螺旋解开，两条链分别作为模板，合成子代DNA分子的过程。\n\n- **复制起始点（origin）**：含 100～200 bp 的特定DNA片段，细胞中有识别起始点的特殊蛋白质；复制在此处开始，双链分开形成**复制叉（replication fork）**。\n- **合成方向**：DNA聚合酶催化 dNTP 的 α-磷酸基与引物 3'-OH 共价结合并释放 PPi，故新链生长方向均为 **5' → 3'**；所产生的 PPi 被焦磷酸酶水解，使反应趋向完成。\n- DNA聚合酶不能从无到有启动，需**引物（Primer）**提供游离 3'-OH 端。",
    "mermaid": None,
    "related_ids": ["gen_04", "gen_22"],
    "interaction_note": "DNA复制与RNA转录都以5'→3'方向合成（gen_22），但复制必须有引物（gen_04），转录不需要引物（gen_22），这是两者核心差异之一。",
    "source_page": sp(F13, 4),
})

cards.append({
    "id": "gen_03",
    "chapter": C13,
    "title": "原核DNA聚合酶Ⅰ（DNA Pol I）结构与功能",
    "importance": "high",
    "front": "DNA Pol I 经蛋白酶水解后得到哪两个片段？各片段分别具有何种酶活性及功能？",
    "back": "DNA Pol I 由一条多肽链组成，相对分子质量 109 kDa，含 1 个 Zn²⁺（酶活性必需）。\n\n有限水解后得到：\n1. **34 kDa 小片段**：含 **5' → 3' 核酸外切酶活性**，由 5' 端水解DNA，主要切除完成片段5'端的 **RNA引物**（每次切除约10个核苷酸）。\n2. **76 kDa 大片段（Klenow片段）**：含 **DNA聚合酶活性** 和 **3' → 5' 核酸外切酶活性**。\n\n三项活性总结：\n- **5' → 3' 聚合酶活性**：按模板，将互补dNTP加到引物3'-OH末端，形成磷酸二酯键，合成短链DNA；新进入的dNTP须与模板碱基配对才催化。\n- **3' → 5' 外切酶活性（校对）**：由3'端水解DNA，切除聚合中错误核苷酸，保证极高复制忠实性。\n- **5' → 3' 外切酶活性**：切除RNA引物。",
    "mermaid": None,
    "related_ids": ["gen_04", "gen_05", "gen_06"],
    "interaction_note": "Pol I 负责“收尾”（切除RNA引物、填补缺口），与负责“主体合成”的Pol III（gen_04）分工互补；与合成引物的引物酶（gen_06）形成“拆 vs 建”的互作。",
    "source_page": sp(F13, 9),
})

cards.append({
    "id": "gen_04",
    "chapter": C13,
    "title": "原核DNA聚合酶Ⅲ（DNA Pol III）——主要复制酶",
    "importance": "high",
    "front": "大肠杆菌DNA Pol III 的核心酶与完整酶分别由哪些亚基组成？β亚基和γ复合体各起何作用？",
    "back": "DNA Pol III 是原核生物主要的DNA复制酶。\n\n- **核心酶**：α、ε、θ 三种亚组分\n- **完整酶**：核心酶 + β 亚基（4个，形成环状“夹子”夹住模板DNA，使核心酶二聚化） + γ复合体（γ₂δδ'χψ，帮助β亚基安装/拆下模板DNA，促进复制体装配）\n\n酶活性与功能：\n- α：5' → 3' DNA聚合酶活性\n- ε：3' → 5' 核酸外切酶活性（校对）\n- β夹子：极大提高持续合成能力\n\n与DNA Pol I对比（聚合速度/持续合成能力/分子数）：\n| 酶 | 聚合速度(nt/s) | 持续合成能力 | 细胞内分子数 | 主要功能 |\n|---|---|---|---|---|\n| Pol I | 16-20 | 3-200 | 400 | 切除引物、填补缺口、修复 |\n| Pol II | 40 | 1,500 | 100 | 修复 |\n| Pol III | 250-1000 | ≥500,000 | 10-20 | 复制 |",
    "mermaid": None,
    "related_ids": ["gen_03", "gen_05"],
    "interaction_note": "Pol III 是前导链连续合成及后随链冈崎片段延长的主力酶（gen_05），Pol I（gen_03）随后负责切除其留下的RNA引物并填补缺口，二者衔接完成后随链成熟。",
    "source_page": sp(F13, 11),
})

cards.append({
    "id": "gen_05",
    "chapter": C13,
    "title": "原核DNA半不连续复制：前导链、后随链与冈崎片段",
    "importance": "high",
    "front": "DNA聚合酶只能5'→3'合成，两条亲代链反向排列，如何同时作为模板？前导链与后随链的合成有何不同？",
    "back": "由于DNA聚合酶仅能催化 **5' → 3'** 方向合成，而两条亲代模板链方向相反，故复制呈**半不连续（semidiscontinuous）**模式：\n\n- **前导链（Leading strand）**：向复制叉方向，DNA连续合成。\n- **后随链（Lagging strand）**：远离复制叉方向，DNA不连续合成，形成短片段即 **冈崎片段（Okazaki fragments）**，最后由DNA连接酶连接。\n\n后随链生成步骤：合成RNA引物 → 合成冈崎片段（延长引物） → 切除RNA引物、填补缺口 → 连接切口。\n\n细菌冈崎片段约 1000～2000 nt；真核冈崎片段约 100～200 nt（相当于一个核小体DNA长度）。",
    "mermaid": None,
    "related_ids": ["gen_01", "gen_04", "gen_06", "gen_07", "gen_11"],
    "interaction_note": "前导链只需一次引物；后继链需反复由引物酶（gen_06）合成引物，Pol III（gen_04）延长，Pol I（gen_03）去引物，连接酶（gen_07）封口。后随链末端问题在真核线性染色体上由端粒酶（gen_11）解决。",
    "source_page": sp(F13, 15),
})

cards.append({
    "id": "gen_06",
    "chapter": C13,
    "title": "引物酶（Primase）与RNA引物",
    "importance": "high",
    "front": "谁负责合成DNA复制所需的RNA引物？引物的长度、方向及后续去除方式是什么？",
    "back": "RNA引物的合成称为“引发”，由 **引物酶（primase）** 完成。\n\n- 引物酶沿模板链向分叉方向前进，断断续续引发生成后随链的RNA引物，合成方向也是 **5' → 3'**。\n- DNA模板上先合成一段与模板互补的RNA引物（约 **10多个核苷酸**），带有游离3'-OH端。\n- DNA聚合酶III在引物3'-OH端逐个加上约 1000～2000 个互补dNTP完成冈崎片段。\n- RNA引物的消除和缺口填补由 **DNA聚合酶Ⅰ** 完成（5' → 3' 外切酶切除引物，聚合酶活性填补缺口），最后由DNA连接酶连接。",
    "mermaid": None,
    "related_ids": ["gen_03", "gen_04", "gen_07"],
    "interaction_note": "引物酶“造引物”，Pol III“建长链”，Pol I“拆引物补缺口”，三者构成后随链成熟的完整流水线；与转录（gen_22）形成鲜明对比——RNA聚合酶无需引物即可从头合成。",
    "source_page": sp(F13, 16),
})

cards.append({
    "id": "gen_07",
    "chapter": C13,
    "title": "DNA连接酶（DNA Ligase）",
    "importance": "high",
    "front": "DNA连接酶的作用是什么？细菌与真核细胞的连接酶辅酶分别是什么？",
    "back": "合成的冈崎片段通过 **DNA连接酶（ligase）** 相互连接，最终形成连续后随链。\n\n- 细菌DNA连接酶仅作用于双链DNA一条链上的切口（nick）。\n- **辅酶**：细菌为 **NAD⁺**；真核细胞和噬菌体为 **ATP**。\n- 连接酶催化磷酸二酯键形成，封口后形成完整DNA双链。",
    "mermaid": None,
    "related_ids": ["gen_05", "gen_15"],
    "interaction_note": "连接酶是后随链冈崎片段连接的最后一步（gen_05），也在切除修复（gen_15）的最后一步中将新合成片段与旧断链连接，体现“封口”功能的复用。",
    "source_page": sp(F13, 17),
})

cards.append({
    "id": "gen_08",
    "chapter": C13,
    "title": "母体DNA双链分离：拓扑异构酶、解旋酶、SSB",
    "importance": "high",
    "front": "复制过程中母体DNA双链的分离依赖哪些蛋白？各自作用及抑制药物是什么？",
    "back": "母体DNA双链分离涉及三类因子：\n1. **DNA旋转酶 = 拓扑异构酶II（Topoisomerase II）**：使DNA双螺旋松驰，释放前进超螺旋；抗菌药 **左氧氟沙星** 可抑制。\n2. **解旋酶（Helicase）**：利用ATP提供能量，解开DNA双螺旋。\n3. **单链结合蛋白（SSB）**：结合并稳定单链模板，防止重新退火和核酸酶降解。\n\n复制终止：大肠杆菌复制终止子（terminator, ter）处，连环体由 **拓扑异构酶IV** 处理。",
    "mermaid": None,
    "related_ids": ["gen_05", "gen_11"],
    "interaction_note": "拓扑异构酶II（gen_08）在复制叉前方解超螺旋，为解旋酶和聚合酶（gen_05）创造空间；复制终止时由拓扑异构酶IV处理连环体（gen_11），与转录终止（gen_19）中的“终止信号”概念形成互文。",
    "source_page": sp(F13, 19),
})

cards.append({
    "id": "gen_09",
    "chapter": C13,
    "title": "真核DNA聚合酶 α, β, γ, δ, ε 及其分工",
    "importance": "high",
    "front": "真核生物至少有5种DNA聚合酶，分别命名为何？简述α、δ、ε作为复制酶的分工，以及β、γ的特殊功能。",
    "back": "真核生物至少有5种DNA聚合酶：**α, β, γ, δ, ε**，基本性质与细菌相同（dNTPs为底物，需模板和引物3'-OH，5'→3'聚合）。\n\n- **DNA聚合酶δ**：具有5'→3'聚合酶和3'→5'外切酶（校对）活性，是主要复制酶；作用需 **PCNA**（增殖细胞核抗原，相当于细菌Pol III的β亚基，形成环状夹子）。\n- **DNA聚合酶ε**：类似Pol δ，也有持续合成与校对功能，是主要复制酶。\n- **DNA聚合酶α**：多亚基酶，合成RNA引物及引物后20～30个核苷酸。\n- **DNA聚合酶β**：功能相当于细菌Pol I，是修复酶，参与DNA修补合成。\n- **DNA聚合酶γ**：线粒体DNA合成酶。\n\n真核辅助蛋白：**RPA**（单链DNA结合蛋白，相当于SSB）、**RFC**（夹子装载体，相当于γ复合体，帮助PCNA安装/拆卸）。",
    "mermaid": None,
    "related_ids": ["gen_04", "gen_11"],
    "interaction_note": "Pol δ/ε 对应细菌Pol III（gen_04）作为主复制酶；Pol α对应引物酶合成引物后衔接DNA合成；Pol β对应Pol I的修复角色；端粒酶（gen_11）解决真核线性染色体后随链末端缩短问题，这是真核相对于原核特有的复制难题。",
    "source_page": sp(F13, 24),
})

cards.append({
    "id": "gen_10",
    "chapter": C13,
    "title": "真核DNA复制与原核DNA复制的异同",
    "importance": "high",
    "front": "真核DNA复制与原核DNA复制的相同点和不同点分别是什么？",
    "back": "**相同点**：半保留复制、半不连续复制、有RNA引物（约10 nt）、有DNA连接酶及各种解旋相关酶和蛋白质；真核也发现冈崎片段（100～200 nt）。\n\n**不同点**：\n1. 真核DNA上有**许多复制起点**；真核复制叉移动速度（1000～3000 bp/min）远慢于原核（50000 bp/min），但因起点多，总复制速度更快。\n2. 真核有至少5种DNA聚合酶（α,β,γ,δ,ε），原核主要为Pol I/II/III。\n3. 真核有PCNA、RPA、RFC等特有复制因子。\n4. 真核线性染色体末端有端粒，由端粒酶复制；原核多为环状DNA，无端粒问题。",
    "mermaid": None,
    "related_ids": ["gen_09", "gen_11"],
    "interaction_note": "本条为对比表“原核 vs 真核 DNA复制”（comparison_tables[0]）的文本依据；与gen_09的酶分工、gen_11的端粒机制共同构成真核复制特殊性。",
    "source_page": sp(F13, 22),
})

cards.append({
    "id": "gen_11",
    "chapter": C13,
    "title": "端粒（Telomere）与端粒酶（Telomerase）",
    "importance": "high",
    "front": "为什么真核线性染色体复制会导致染色体缩短？端粒酶如何解决这个问题？端粒酶属于哪类酶？",
    "back": "真核线性DNA复制时，后随链最后一个冈崎片段的RNA引物被切除后产生缺口，对应模板单链被水解，导致每次复制染色体略微缩短。\n\n**端粒**：线性染色体两端的特殊结构，由许多成串的短重复序列（如 TTGGGG）组成。\n\n**端粒酶**：一种特殊的**逆转录酶**，由蛋白质和RNA两部分组成。复制过程：\n1. 端粒酶以自身RNA为模板，在后随链模板DNA的3'-OH末端延长DNA；\n2. 以延长后的DNA为模板，继续合成后随链。\n\n从RNA为模板合成DNA的方向与一般遗传信息流（转录）相反，故称逆转录。",
    "mermaid": None,
    "related_ids": ["gen_05", "gen_12"],
    "interaction_note": "端粒酶本质是逆转录酶（gen_12），以自身RNA片段为模板反向合成DNA，弥补后随链末端（gen_05）因引物切除导致的染色体缩短，是真核线性染色体维持长度的关键机制。",
    "source_page": sp(F13, 26),
})

cards.append({
    "id": "gen_12",
    "chapter": C13,
    "title": "逆转录作用（RNA指导的DNA合成）",
    "importance": "high",
    "front": "什么是逆转录？逆转录酶的催化特点（底物、引物、方向）是什么？",
    "back": "以RNA为模板合成DNA，与一般遗传信息流（DNA→RNA）方向相反，称为**逆（反）转录**。\n\n逆转录酶（reverse transcriptase）是一种特殊DNA聚合酶，特点：\n- 以RNA为模板，按碱基配对原则（U与A配对）合成互补DNA（cDNA）\n- 需要引物，催化dNTP加在引物3'-OH末端\n- 合成方向为 **5' → 3'**\n\n端粒酶即为一种逆转录酶（gen_11）。",
    "mermaid": None,
    "related_ids": ["gen_11", "gen_22"],
    "interaction_note": "逆转录酶（gen_12）与端粒酶（gen_11）同属RNA→DNA合成；与DNA聚合酶/RNA聚合酶对比（gen_22）时，逆转录酶以RNA为模板、需引物、5'→3'合成，与DNA聚合酶相似，但模板种类不同。",
    "source_page": sp(F13, 27),
})

cards.append({
    "id": "gen_13",
    "chapter": C13,
    "title": "DNA损伤原因与突变类型",
    "importance": "high",
    "front": "DNA损伤的三大原因分别是什么？分别举例？点突变、缺失、插入及移码突变如何定义？",
    "back": "**DNA损伤原因**：\n1. **自发性损伤**：如DNA复制错误，每复制 10⁵ 个核苷酸约有一个碱基错误。\n2. **化学因素**：5-溴尿嘧啶、亚硝酸、烷化剂、苯并芘、黄曲霉素等。\n3. **物理因素**：紫外线、X射线等；紫外线使同一链相邻嘧啶（T-T最易）形成二聚体；X射线可致链断裂。\n\n**突变类型**：\n- **点突变**：单一碱基变异；转换（transition，A↔G或C↔T）、颠换（transversion，嘌呤↔嘧啶）。\n- **缺失（deletion）**：一个或一段核苷酸消失。\n- **插入（insertion）**：一个或一段核苷酸插入。\n- **移码突变**：编码区缺失/插入的核苷酸数不是3的整倍数，导致读框移动，之后翻译氨基酸序列全部混乱。",
    "mermaid": None,
    "related_ids": ["gen_14", "gen_15"],
    "interaction_note": "DNA损伤若不修复固定为突变（gen_13）；修复机制（光复活gen_14、切除修复gen_15）正是对抗损伤的防线，与高忠实性复制（Pol III校对gen_04）共同维持基因组稳定。",
    "source_page": sp(F13, 29),
})

cards.append({
    "id": "gen_14",
    "chapter": C13,
    "title": "光复活修复（直接修复）",
    "importance": "high",
    "front": "光复活修复如何修复紫外线引起的嘧啶二聚体？关键酶是什么？",
    "back": "**光复活修复（直接修复）**：\n1. 光复活酶结合于含嘧啶二聚体的损伤部位；\n2. 酶被可见光激活；\n3. 修复后释放酶，DNA恢复正常结构。\n\n关键酶：**光复活酶**。该修复直接逆转损伤，无需切除核苷酸，故属直接修复。",
    "mermaid": None,
    "related_ids": ["gen_13", "gen_15"],
    "interaction_note": "光复活（gen_14）专门处理紫外线诱导的嘧啶二聚体（gen_13的物理损伤），与切除修复（gen_15）形成“直接逆转 vs 切除重合成”两条修复通路。",
    "source_page": sp(F13, 31),
})

cards.append({
    "id": "gen_15",
    "chapter": C13,
    "title": "切除修复（Excision Repair）",
    "importance": "high",
    "front": "切除修复的四个基本步骤是什么？分别由哪些酶完成？",
    "back": "**切除修复（excision repair）** 是各种生物细胞中最普遍的DNA损伤修复方式，基本步骤：\n1. **核酸内切酶**识别损伤位点，在5'-端切开磷酸二酯键；\n2. **5' → 3' 核酸外切酶**切除含损伤的DNA片段；\n3. **DNA聚合酶**以完整互补链为模板，按5' → 3'方向合成DNA填补空隙；\n4. **DNA连接酶**将新合成片段与原来断链连接。\n\n该修复使DNA结构恢复原样，重新执行原有功能。",
    "mermaid": None,
    "related_ids": ["gen_13", "gen_07"],
    "interaction_note": "切除修复的第3步由DNA聚合酶按5'→3'填补（与复制方向一致），第4步由DNA连接酶封口（gen_07），与后随链成熟的“填补-连接”逻辑相通。",
    "source_page": sp(F13, 32),
})

# ================= 第14章 RNA 转录 =================

cards.append({
    "id": "gen_16",
    "chapter": C14,
    "title": "转录概述与编码链/非编码链",
    "importance": "high",
    "front": "什么是转录？主要产物有哪些？编码链（有义链）与非编码链（反义链）如何定义？",
    "back": "在DNA指导下RNA的合成称为**转录**，是遗传信息表达的第一步。\n\n主要产物：**mRNA、rRNA、tRNA**（并非所有基因都编码蛋白质，部分编码rRNA或tRNA）。\n- mRNA：携带遗传信息到核糖体，作为翻译模板。\n\n**链的定义**：\n- **模板链 = 非编码链 = 反义链 (−)**：RNA聚合酶以此为模板合成RNA。\n- **编码链 = 有义链 (+)**：序列与RNA相同（除T替换为U），不直接作为模板。\n\n**位点命名**：转录起始位点记 **+1**，向5'方向为“上游”（-1, -2…），向3'方向为“下游”（+2, +3…），不存在“0”。",
    "mermaid": None,
    "related_ids": ["gen_02", "gen_22"],
    "interaction_note": "转录起始位点+1（gen_16）对应复制起始点origin（gen_02），都是合成起点；但复制起始点是识别蛋白结合的特定DNA片段（100-200 bp），启动子则是RNA聚合酶识别序列（gen_22）。",
    "source_page": sp(F14, 3),
})

cards.append({
    "id": "gen_17",
    "chapter": C14,
    "title": "原核RNA聚合酶亚基结构与功能",
    "importance": "high",
    "front": "大肠杆菌RNA聚合酶全酶由哪些亚基组成？核心酶是什么？σ、β、β'、α亚基分别起什么作用？",
    "back": "大肠杆菌RNA聚合酶全酶：**α₂ββ'ωσ**；其中 **α₂ββ'ω** 称为**核心酶**。\n\n各亚基功能：\n- **σ**：识别模板DNA上的**启动子**（决定起始位点和专一性）。\n- **β**：结合NTPs（底物）。\n- **β'**：与模板DNA结合；\n- **β和β'**：共同组成酶的催化中心，催化磷酸二酯键形成。\n- **α**：核心酶装配所必需，与启动子上游元件和活化因子结合。\n\nRNA聚合酶外形犹如蟹爪，中间为结合DNA和RNA的通道。\n\n转录催化反应：4种NTP聚合成与模板DNA互补的RNA，释放 PPi；第一个核苷酸带3个磷酸基；合成方向 5' → 3'。",
    "mermaid": None,
    "related_ids": ["gen_22", "gen_02"],
    "interaction_note": "σ亚基识别启动子（gen_22）相当于复制中识别origin的特殊蛋白（gen_02）；核心酶催化磷酸二酯键形成（gen_17）与DNA聚合酶催化dNTP聚合（gen_02）在化学本质上相同，但底物不同（NTPs vs dNTPs）。",
    "source_page": sp(F14, 10),
})

cards.append({
    "id": "gen_18",
    "chapter": C14,
    "title": "原核启动子：-35序列与-10序列",
    "importance": "high",
    "front": "原核启动子的两个共识序列分别是什么？各自位置、结合亚基及作用？启动子区域范围是多少？",
    "back": "原核转录起始：启动子区域 **-70 到 +30**。\n\n两个共识序列：\n- **-35 序列**：TTGACA，与 **σ亚基**结合；\n- **-10 序列**：TATAAT，有利于DNA局部解链（Pribnow box）。\n\n两者间距 **16～19 bp**，距离太长或太短均影响转录效率。\n\n**启动子（promotor）**：RNA聚合酶识别、结合和开始转录的一段DNA序列。**终止子（terminator）**：提供转录停止信号的DNA序列。",
    "mermaid": None,
    "related_ids": ["gen_17", "gen_19"],
    "interaction_note": "启动子决定“在哪里开始”（gen_18），终止子决定“在哪里结束”（gen_19）；启动子上的-10序列利于局部解链，与复制中解旋酶/SSB分离双链（gen_08）共同服务于模板链暴露。",
    "source_page": sp(F14, 11),
})

cards.append({
    "id": "gen_19",
    "chapter": C14,
    "title": "原核转录终止：ρ依赖与ρ非依赖",
    "importance": "high",
    "front": "原核转录终止的两种机制分别是什么？ρ因子和茎环结构各在何种机制中起作用？",
    "back": "原核转录终止有两种机制：\n\n1. **ρ依赖性终止（Rho-Dependent）**：依赖蛋白 **ρ** 和DNA序列 **ter终止子**。ρ是ATP依赖性解旋酶；ter前的倒置重复形成茎环使RNAP暂停，ρ沿RNA追赶RNAP，找到转录泡并解开，释放RNA链。\n2. **ρ非依赖性终止（Rho-Independent）**：仅依赖DNA终止位点序列。特征：**倒置重复（富G:C）**在RNA中形成**茎环（hairpin）**，随后编码 **6-8个A** 的序列（转录出U-rich RNA）；茎环折叠破坏RNAP与RNA产物的相互作用，U-rich RNA与模板解离，复合体崩溃，终止延伸。\n\nRNAP在终止位点暂停，给茎环折叠或ρ追赶留出时间。",
    "mermaid": None,
    "related_ids": ["gen_18", "gen_11"],
    "interaction_note": "两种终止机制均依赖特定DNA终止序列（gen_19），与复制终止的ter位点（gen_11）形成互文；ρ非依赖的茎环机制也预示了真核mRNA剪接中RNA二级结构的重要性（gen_24）。",
    "source_page": sp(F14, 13),
})

cards.append({
    "id": "gen_20",
    "chapter": C14,
    "title": "真核RNA聚合酶 I、II、III 及其产物与敏感性",
    "importance": "high",
    "front": "真核生物有几种RNA聚合酶？分别位于何处、合成何种RNA、对α-鹅膏蕈碱的敏感性如何？",
    "back": "利用α-鹅膏蕈碱抑制作用将真核RNA聚合酶分为三类：\n\n| RNA聚合酶 | 分布 | 合成RNA类型 | 对α-鹅膏蕈碱敏感性 |\n|---|---|---|---|\n| RNA聚合酶I | 核仁 | rRNA | 不敏感 |\n| RNA聚合酶II | 核质 | mRNA | 低浓度敏感 |\n| RNA聚合酶III | 核质 | tRNA、5S rRNA | 高浓度敏感 |",
    "mermaid": None,
    "related_ids": ["gen_21", "gen_24"],
    "interaction_note": "三类聚合酶分工明确（gen_20）：Pol II转录mRNA后需加工（gen_23）；抑制剂表（gen_21）利用差异性敏感性实现选择性抑制；与原核仅一种RNA聚合酶（gen_17）形成对比。",
    "source_page": sp(F14, 18),
})

cards.append({
    "id": "gen_21",
    "chapter": C14,
    "title": "转录的选择性抑制剂",
    "importance": "high",
    "front": "利福平、放线菌素D、α-鹅膏蕈碱分别靶向哪种酶？抑制作用机制是什么？",
    "back": "|\n| 抑制剂 | 靶酶 | 抑制作用 |\n|---|---|---|\n| 利福平 | 细菌RNA聚合酶 | 与β亚基结合，阻止起始 |\n| 放线菌素D | 真核RNA聚合酶Ⅰ | 与DNA结合，阻止延伸 |\n| α-鹅膏蕈碱 | 真核RNA聚合酶Ⅱ | 与RNA聚合酶Ⅱ结合 |\n\n放线菌素D也能结合细菌RNA聚合酶与DNA，阻止延伸。",
    "mermaid": None,
    "related_ids": ["gen_20", "gen_17"],
    "interaction_note": "抑制剂的选择性印证了真核三类RNA聚合酶（gen_20）及原核RNA聚合酶（gen_17）的分子差异，可用于实验上区分原核与真核转录。",
    "source_page": sp(F14, 19),
})

cards.append({
    "id": "gen_22",
    "chapter": C14,
    "title": "DNA聚合酶 vs RNA聚合酶：异同对比",
    "importance": "high",
    "front": "DNA聚合酶与RNA聚合酶在底物、模板、引物、合成方向、校对功能上有何异同？",
    "back": "|\n| 比较项目 | DNA聚合酶 | RNA聚合酶 |\n|---|---|---|\n| 底物 | 4种dNTPs | 4种NTPs |\n| 模板 | 需要DNA或RNA模板 | 需要DNA或RNA模板 |\n| 引物 | **需要** | **不需要，从头合成** |\n| 链的生长方向 | 5' → 3' | 5' → 3' |\n| 校对功能 | 有，3' → 5' 外切核酸酶活性 | **没有** |\n|\nRNA聚合酶无校正活性对细胞并无很大害处：RNA分子寿命短、拷贝数多且可重复转录，偶尔错误可被容忍；而DNA是遗传物质，必须高忠实性保存。",
    "mermaid": None,
    "related_ids": ["gen_02", "gen_17", "gen_16"],
    "interaction_note": "这是“DNA复制 vs RNA转录”对比表（comparison_tables[2]）的核心依据；引物需求差异（需要vs不需要）是两者最本质的化学区别，解释了为什么复制需引物酶（gen_06）而转录不需。",
    "source_page": sp(F14, 9),
})

cards.append({
    "id": "gen_23",
    "chapter": C14,
    "title": "真核mRNA前体加工：5'帽、3' PolyA尾、剪接",
    "importance": "high",
    "front": "真核mRNA前体（hnRNA）的加工修饰包括哪三项？各自的作用是什么？",
    "back": "真核转录产物为mRNA前体（核内不均一RNA，hnRNA），需经加工才具备活性，包括：\n\n1. **5'-端甲基化“帽子”结构**：7-甲基鸟苷（m7G），提高mRNA稳定性、参与翻译起始识别。\n2. **3'-端“多聚A尾”（Poly A）**：100～200个腺苷酸，延长mRNA寿命、增强翻译效率、帮助mRNA转运。\n3. **内含子转录成分的剪接**：切除mRNA前体中的内含子，将外显子拼接起来。\n\n原核tRNA/rRNA前体也需加工（去除多余核苷酸、连接CCA、碱基修饰如甲基化/脱氨/还原），但原核mRNA一般不需要加工。",
    "mermaid": None,
    "related_ids": ["gen_24", "gen_20"],
    "interaction_note": "5'帽与3' PolyA尾决定成熟mRNA的稳定性和翻译（gen_23）；剪接去除内含子（gen_24），这也是逆转录得到的cDNA与基因组DNA的主要结构差异来源（cDNA无内含子）。",
    "source_page": sp(F14, 24),
})

cards.append({
    "id": "gen_24",
    "chapter": C14,
    "title": "mRNA剪接机制：剪接体、套索与二次转酯反应",
    "importance": "high",
    "front": "真核mRNA剪接由什么机构完成？内含子如何以套索形式切除？外显子如何拼接？",
    "back": "**剪接（splicing）**：切除mRNA前体中内含子转录部分，将外显子转录部分拼接起来。\n\n- **剪接体**：多种snRNA与蛋白质共同组成的核蛋白复合物，参与剪接加工。\n- **套索结构**：内含子以套索（lariat）形式切除，外显子被拼接。\n- **二次转酯反应**：剪接过程经历两次转酯反应完成内含子切除和外显子连接。\n\n成熟真核mRNA的结构特点：5'端有 m7G5'ppp5'N1mN2m…（“帽子”结构）；3'端有100～200个腺苷酸的“多聚A尾巴”。",
    "mermaid": None,
    "related_ids": ["gen_23", "gen_20"],
    "interaction_note": "剪接决定最终编码序列（gen_24）；因有剪接，逆转录酶以成熟mRNA为模板合成的cDNA与基因组DNA的主要差异是**cDNA无内含子**（gen_12与gen_24的互文点）。",
    "source_page": sp(F14, 26),
})

# ================= comparison_tables =================

comparison_tables = [
    {
        "title": "原核 vs 真核 DNA 复制对比",
        "chapter": "分子遗传汇总",
        "markdown_table": (
            "| 比较项目 | 原核DNA复制 | 真核DNA复制 |\n"
            "|---|---|---|\n"
            "| 复制方式 | 半保留复制 | 半保留复制 |\n"
            "| 连续性 | 半不连续复制（前导连续/后随断续） | 半不连续复制 |\n"
            "| 复制起始点 | 通常单一起始点（环状DNA） | 多个复制起点（线性染色体） |\n"
            "| 复制叉移动速度 | ~50,000 bp/min（快） | ~1,000–3,000 bp/min（慢），但总速度更快 |\n"
            "| DNA聚合酶种类 | Pol I / II / III（Pol III为主复制酶） | α / β / γ / δ / ε（δ、ε为主复制酶） |\n"
            "| 引物酶 | 引物酶合成约10 nt RNA引物 | Pol α合成RNA引物及后20–30 nt DNA |\n"
            "| 引物去除与缺口填补 | DNA Pol I（5'→3'外切酶切除引物，聚合酶填补） | 类似Pol I的修复酶（Pol β）参与 |\n"
            "| 片段连接 | DNA连接酶，辅酶 NAD⁺ | DNA连接酶，辅酶 ATP |\n"
            "| 单链结合蛋白 | SSB | RPA |\n"
            "| 夹子/装载体 | β夹子 + γ复合体 | PCNA + RFC |\n"
            "| 拓扑异构酶 | 拓扑异构酶II（松驰），终止时拓扑异构酶IV处理连环体 | 同类拓扑异构酶参与 |\n"
            "| 线性染色体末端 | 多为环状DNA，无端粒问题 | 有端粒（TTGGGG重复），由端粒酶（逆转录酶）复制 |\n"
            "| 冈崎片段长度 | ~1,000–2,000 nt | ~100–200 nt（约一个核小体DNA长度） |\n"
        ),
    },
    {
        "title": "原核 vs 真核 转录对比",
        "chapter": "分子遗传汇总",
        "markdown_table": (
            "| 比较项目 | 原核转录 | 真核转录 |\n"
            "|---|---|---|\n"
            "| RNA聚合酶种类 | 1种（全酶 α₂ββ'ωσ，核心酶 α₂ββ'ω） | 3种：Pol I（rRNA）、Pol II（mRNA）、Pol III（tRNA/5S rRNA） |\n"
            "| σ因子 | σ亚基识别启动子，决定起始专一性 | 无σ因子，由通用转录因子辅助识别启动子 |\n"
            "| 启动子共识序列 | -35 (TTGACA) 与 -10 (TATAAT)，间距16–19 bp | TATA盒等（CAAT、GC盒），位置更灵活 |\n"
            "| 引物需求 | 不需要引物，从头合成 | 不需要引物，从头合成 |\n"
            "| 合成方向 | 5' → 3' | 5' → 3' |\n"
            "| 转录与翻译耦合 | 可耦合（无核膜分隔） | 不耦合（转录于核内，翻译于胞质） |\n"
            "| 转录终止 | ρ依赖性（ρ解旋酶+ter）和ρ非依赖性（茎环+U-rich） | 多聚A信号及下游元件，机制更复杂 |\n"
            "| mRNA加工 | mRNA一般不需加工；tRNA/rRNA前体需加工 | mRNA前体需5'加帽、3'加PolyA尾、剪接内含子 |\n"
            "| 抑制剂 | 利福平（β亚基，阻止起始）；放线菌素D（阻止延伸） | 放线菌素D（Pol I）；α-鹅膏蕈碱（Pol II，低浓度敏感；Pol III高浓度敏感） |\n"
            "| 校对功能 | 无 | 无 |\n"
        ),
    },
    {
        "title": "DNA 复制 vs 转录 对比",
        "chapter": "分子遗传汇总",
        "markdown_table": (
            "| 比较项目 | DNA复制 | RNA转录 |\n"
            "|---|---|---|\n"
            "| 遗传信息流向 | DNA → DNA | DNA → RNA |\n"
            "| 模板 | 亲代DNA双链各一条 | 模板链（非编码/反义链，−） |\n"
            "| 底物 | 4种 dNTPs | 4种 NTPs |\n"
            "| 引物 | **需要**引物（RNA引物，由引物酶合成） | **不需要**引物，从头合成 |\n"
            "| 引物酶参与 | 需引物酶（primase） | 不需 |\n"
            "| 合成方向 | 5' → 3' | 5' → 3' |\n"
            "| 酶系 | DNA聚合酶Ⅰ/Ⅲ、引物酶、连接酶、解旋酶、拓扑异构酶等 | RNA聚合酶（核心酶+σ因子/通用因子） |\n"
            "| 校对功能 | 有（DNA聚合酶 3'→5' 外切酶活性） | 无（RNA聚合酶无校正活性） |\n"
            "| 复制/转录范围 | 整个DNA分子（或大片段） | 仅转录所需基因片段 |\n"
            "| 产物 | 子代DNA分子（半保留） | mRNA/rRNA/tRNA |\n"
            "| 产物加工 | 一般不需加工（除去除引物外） | 真核mRNA需加帽、加尾、剪接 |\n"
            "| 生物学意义 | 遗传信息传递，保持物种稳定 | 遗传信息表达的第一步，指导蛋白质合成 |\n"
        ),
    },
]

data = {
    "module_id": "genetics",
    "module_name": "分子遗传：DNA与RNA合成（第13-14章）",
    "cards": cards,
    "comparison_tables": comparison_tables,
}

os.makedirs(OUT_DIR, exist_ok=True)
with open(OUT_FILE, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"写入完成：{OUT_FILE}")
print(f"卡片总数：{len(cards)}")
print(f"对比表总数：{len(comparison_tables)}")
