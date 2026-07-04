# 新能源电力一体化科研全流程技能仓库 (New Energy IES Research Skills Pack)

本仓库包含了专为新能源电力及综合能源系统（IES）科研工作者打造的 **单入口 + 引用规程（references/）+ 自动化脚本（scripts/）** 架构的高级 Agent 技能包（Skills Pack）V1.3 终极版。本设计完全遵循并复刻了 `scipilot` 架构。

---

## 1. 仓库目录结构

```text
new-energy-ies-research-skills/
├── README.md                  # 本仓库说明文档与使用说明
├── LICENSE                    # MIT 开源协议
├── .gitignore                 # Git 忽略配置
├── SKILL.md                   # 唯一的入口 Skill 协调器文件 (Frontmatter 注册)
├── skills.json                # 显式声明指向（注册当前文件夹）
├── references/                # 引用规程与指南 (view_file 按需加载)
│   ├── literature_review.md   # 前沿文献扫描与精读规范
│   ├── topic_selector.md      # 选题打分与可行性矩阵
│   ├── model_solver.md        # 数学物理边界校验与 MVM 指南
│   ├── dataset_engineer.md    # 时序数据清洗物理对齐规范
│   ├── experiment_viz.md      # 对比实验与 Claim-Evidence Map 规范
│   └── academic_writing.md    # 参考论文结构迁移与低模板化写作检查
└── scripts/                   # 自动化校验与剖析 Python 脚本
    ├── verify_yaml.py         # 校验 SKILL.md 前导 YAML 格式
    ├── profile_dataset.py     # 检查风光荷出力越限与时区相位偏差
    ├── check_constraints.py   # 校验 CHP 电热效率与 ESS SOC 状态转移公式
    └── claim_auditor.py       # 正文数值与 CSV 仿真结果一致性交叉审计
```

---

## 2. 核心红线原则 (Taboos)

本仓库强制实施以下红线规范，确保项目目录干净无杂质：
1. **唯一日志文件规范**：
   - 整个论文研究工程中，**仅允许生成唯一一个过程日志文件：`research_log.md`**。
   - 所有中间分析（包括文献蓝图、打分矩阵、MVM 日志、数据清洗及证据映射）必须全部以追加的形式记录在 `research_log.md` 尾部。
   - **日志只增不删**：每次迭代必须以新时间戳追加，并注明替代了哪一阶段旧结论（如标记 `superseded/已替代`）。
   - 禁止生成任何独立的 solver_log、run_log、experiment_log 或 review_report。
2. **唯一有效资产规范**：
   - 工作区外部的物理资产（除日志外）只保留当前唯一有效版本（当前最优代码、数据集、正文、图片）。任何更新直接覆盖，不保留历史备份。
3. **最干净模型与代码**：
   - 严禁在代码、模型中遗留对过去版本的修改注释或对比解释。
4. **深入范式学习与严禁抄袭**：
   - 先深入学习目标文献的章节功能、段落功能、论证顺序、图表解释方式和句式节奏。严禁抄袭或拼贴原句、原段落、原公式编号和创新表述，必须完全使用自己的研究对象重新推导起草。

---

## 3. 本地安装与触发

1. **工作空间部署**：
   将 `new-energy-ies-research-skills` 目录放置在您工作空间的自定义配置目录中（例如 `.agents/skills/new-energy-ies-research-skills`）。
2. **在全局/项目 skills.json 中加载**：
   ```json
   {
     "entries": [
       { "path": "path/to/new-energy-ies-research-skills" }
     ]
   }
   ```
3. **激活**：
   直接使用总控管线提示词即可激活：
   > *“请使用 new-energy-research-pipeline 技能，针对我的课题进行选题和可行性打分。”*
