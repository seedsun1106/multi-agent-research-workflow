> [!WARNING]
> **状态：v0.1 待审草案。** 本提案不是现行主链，也不代表已新增一个可视化 Agent；不得当作已实现架构展示。

# 桥 Schema v0.1（刀刀 ⇄ 可视化 Agent 接口草案）

> **状态**：v0.1 草案 · 待种子审 ｜ 出稿 2026-11-11（种子「全盘确定」授权）｜ 架构依据：2026-10-30 双 agent 分工方案（刀刀＝分析线四步全包含需求匹配计算；可视化 Agent＝只渲染不算）＋ ACI 三条（参数自解释／防呆／示例与边界）＋ 分派四要素（LN-003）＋ 文件直写回传（LN-003 L50-52）
> **存放**：规则与模板库（规则资产）；版本管理：定稿后 v1.0，字段变更 +0.1

---

## 一、设计原则（从哪来）

1. **ACI 三条**：参数名自解释（像给新人写 docstring）；防呆设计（必填项强制、边界写死）；定义内嵌示例与边界
2. **分派四要素**：objective／output_format／tools_guidance／boundaries——每字段对应其一
3. **文件直写**：数据不走对话转述，双方读写共享文件；回传只给「路径＋结论＋不确定项」
4. **单向数据流**：刀刀→可视化 Agent 只发一次派发单；产物落文件回传引用

## 二、Schema 本体（JSON）

```json
{
  "schema_version": "dadao-visual-bridge-v0.1",
  "task": {
    "objective": "（必填·string）一句话任务目标，如「将 A1 组 4 款产品活力评级渲染为对比仪表盘」",
    "output_format": "（必填·string）交付物类型与形态，如「HTML 仪表盘／静态图表 PNG／交互网页」",
    "tools_guidance": "（选填·string）渲染工具建议，如「charts skill / ECharts」；留空＝由可视化 Agent 自选",
    "boundaries": "（必填·string，固定值）只渲染不算：禁止自行检索、禁止修改数据、禁止新增分析结论；数据疑问只回传提问"
  },
  "data": {
    "source_file": "（必填·string）主线数据文件绝对路径——可视化 Agent 只读此文件",
    "data_summary": "（必填·string，≤500字）核心结论速览，供渲染时把握重点",
    "uncertainties": "（选填·string）数据中的不确定项/缺失标注，渲染须原样保留标注"
  },
  "return": {
    "artifact_file": "（必填·string）产物落盘路径（草稿区）",
    "core_conclusion": "（必填·string，≤200字）渲染完成情况一句话",
    "open_questions": "（选填·string）渲染中发现的数据疑问，≤3 条"
  },
  "meta": {
    "dispatched_by": "刀刀-主线",
    "date": "YYYY-MM-DD",
    "task_ref": "台账任务编号（如有）"
  }
}
```

## 三、字段说明（ACI：docstring 式）

| 字段 | 谁填 | 防呆规则 |
|---|---|---|
| task.objective | 刀刀 | 禁止含分析指令（分析全在刀刀侧完成） |
| task.output_format | 刀刀 | 不确定时与种子确认后再派 |
| task.boundaries | 刀刀 | 固定值，逐字不变——可视化 Agent 越界即退回 |
| data.source_file | 刀刀 | 仅主线库/草稿区内路径；文件须已存在且刀刀已校验 |
| data.data_summary | 刀刀 | 上限 500 字（与三要素摘要口径一致） |
| return.* | 可视化 Agent | artifact_file 必须实际落盘后才能填；core_conclusion 禁止夹带新分析 |

## 四、示例（填充范例）

```json
{
  "schema_version": "dadao-visual-bridge-v0.1",
  "task": {
    "objective": "将 PA 赛道 A1 组（豆包/千问/元宝/Spark）厂商可持续性评级渲染为对比仪表盘",
    "output_format": "HTML 仪表盘（含评级矩阵＋活力三档色标）",
    "tools_guidance": "charts skill",
    "boundaries": "只渲染不算：禁止自行检索、禁止修改数据、禁止新增分析结论；数据疑问只回传提问"
  },
  "data": {
    "source_file": "/home/z/my-project/知识库/品类目录/产品活力表-A1组-V0.1-20261024.md",
    "data_summary": "四款均为🟢待校验；Spark 商业化标签官方实锤转正；其余三家评级依据为公开数据推断，渲染时保留待校验标注",
    "uncertainties": "三家 🟢 评级未经种子校验，色标旁须带「待校验」角标"
  },
  "return": { "artifact_file": "", "core_conclusion": "", "open_questions": "" },
  "meta": { "dispatched_by": "刀刀-主线", "date": "2026-11-11", "task_ref": "—" }
}
```

## 五、边界与升级路径

- 本 schema 只管「刀刀→可视化」单向派发；种子→刀刀、群线桥接不在本 schema 范围
- v0.1 草案经种子审定后升 v1.0；实战跑 2-3 单后按 EC 机制复盘修订
- 关联规则：完整指令 V1.6 第三部分（三级协作文件直写回传）· 第十七部分第 4 条（ACI 约束出处）
