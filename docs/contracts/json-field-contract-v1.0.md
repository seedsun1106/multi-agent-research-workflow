> [!WARNING]
> **历史版本快照。** 本文件用于追溯规则演化，不代表 2026-11-16 之后的现行角色能力表或数据链；权威口径见 `STATUS.md`。

# 老吴 JSON 字段契约 V1.0

> 刀刀（数据生产）与老吴（页面渲染）之间的"对账单"，约定每个 JSON 文件
> 有哪些字段、叫什么名、怎么对应到原型。更新日期：2026-11-03
> 依据：Excel 12 表真实表头 + 原型 RECS 真实字段（均已核对，非凭记忆）

## 一、设计原则（先看懂逻辑）

1. **JSON 按 Excel 表结构规范化导出**，一个表对应一个 JSON，字段用 snake_case，
   各表通过 ID 关联（product_id、scenario_id…），不写中文主键。
2. **老吴不直接渲染原始 JSON**，而是在 `utils/` 写纯函数把多张表 join 成
   页面需要的视图模型（即原型里的 RECS）。数据层规范、视图层组装，职责分开。
3. 字段命名统一 snake_case；空值用 `null` / 空数组，禁止编造默认值。
4. 只导出前端需要的表；`00_使用说明`、`04_测试任务集`（评测内部用，不展示）不导出。

## 二、JSON 文件清单（放 src/data，共 10 个）

| 文件名 | 来源 Excel 表 | 用途 |
|---|---|---|
| scenarios.json | 01_场景表 | 场景定义 |
| products.json | 02_产品表 | 产品主数据 |
| dimensions.json | 03_评测维度 | 评分维度与权重 |
| evaluations.json | 05_评测记录 | 各维度评分 |
| advantages.json | 06_优势库 | 优势（含成立边界） |
| disadvantages.json | 07_劣势库 | 劣势（含严重度） |
| voices.json | 08_用户声音 | 正/负用户反馈 |
| prices.json | 09_价格额度 | 档位价格与额度 |
| sources.json | 10_来源库 | 硬数字出处 |
| recommendations.json | 11_推荐结果 | 各场景首选/备选 |

## 三、各文件字段定义（snake_case ← Excel 列）

**products.json**
| 字段 | 类型 | ← Excel 列 |
|---|---|---|
| product_id | string | 产品ID |
| name | string | 产品名称 |
| feature_name | string | 英文名/功能名 |
| vendor | string | 厂商 |
| release_date | string | 发布时间 |
| tagline | string | 一句话定位 |
| platform | string | 平台 |
| data_processing | string | 数据处理方式 |
| china_availability | enum | 中国可用性（见枚举） |
| availability_note | string | 可用性备注 |
| website | string | 官网 |
| record_date | string | 记录日期 |

**scenarios.json**：scenario_id, name, definition, typical_tasks, target_users,
core_dimensions, status, notes
**dimensions.json**：dimension_id, scenario_id, name, definition,
measure_method, weight, notes
**evaluations.json**：evaluation_id, scenario_id, product_id, dimension_id,
score(1-5 或 null), basis, score_type, eval_version, source_ids[]
**advantages.json**：advantage_id, scenario_id, product_id, title,
applicable_scenario, detail, boundary, source_ids[]
**disadvantages.json**：disadvantage_id, scenario_id, product_id, title,
severity(enum), affected_version, trigger_scenario, detail, user_cost,
mitigation, source_ids[]
**voices.json**：voice_id, scenario_id, product_id, sentiment(enum),
user_role, summary, source_type, source_date
**prices.json**：price_id, product_id, tier, monthly_fee_usd(number),
annual_discount, dr_quota, limitations, verify_status(enum),
source_ids[], fetch_date
**sources.json**：source_id, source_type, title, url, publish_date,
fetch_date, credibility, notes
**recommendations.json**：recommendation_id, scenario_id, user_type,
rank(enum), product_id, reason, key_warning, update_date, basis_ids[]

## 四、JSON → 原型 RECS 映射（老吴 utils 组装主推荐卡）

环境三档先选推荐记录，再用 product_id 关联各表拼出 RECS：

| RECS 字段 | 数据来源（join 逻辑） |
|---|---|
| env：daily/tech/unsure | recommendations.user_type 过滤；unsure 默认按 daily |
| product | products.name |
| en | products.vendor + feature_name |
| oneLiner | products.tagline |
| avail / availClass | products.china_availability 映射（domestic→ok，blocked→warn） |
| price | prices 中该产品各档位拼接 |
| reasons[] | advantages 按 scenario_id+product_id 筛选，取 detail+boundary |
| warns[] | disadvantages 按 scenario_id+product_id 筛选 |
| pills[] | evaluations 按产品各维度 score 组装，缺失显示"待实测" |
| score | recommendations.reason |
| ribbon / stamp | scenarios.name + recommendations.rank 组装 |

环境三档对应：daily→日常用户首选（P06 Kimi）；tech→技术型首选（P01 ChatGPT）；
unsure→默认 daily（稳妥推荐 Kimi）。

## 五、枚举值约定（中英对照，前端按此映射）

- **china_availability**：`domestic` 国内可直接用（P06/P07）｜
  `blocked` 需特殊网络+海外账户（P01–P04）｜`unknown` 待核实（P05）
- **severity**：`critical` 严重 ｜ `medium` 中等 ｜ `minor` 轻微
- **verify_status**：`verified` 已核实 ｜ `unverified` 未核实 ｜ `conflict` 冲突
- **sentiment**：`positive` 正面 ｜ `negative` 负面
- **rank**：`primary` 首选 ｜ `alternative` 备选 ｜ `conditional` 条件推荐
- **score**：1–5 整数；待实测用 `null`，不用 0

## 六、空值与诚实口径（对应刀刀/种子规则）

- 评分缺失 → `null`，页面显示"待验证/待实测"，禁止填 0 或自造分。
- 文本未核实 → 保留"未核实"；来源冲突 → 保留多口径并标 `conflict`。
- 数组无记录 → `[]`；硬数字必须能在 sources.json 按 source_id 找到 URL。
- 老吴只读取渲染，不修改任何 JSON 内容；字段缺失主动报小峰，不自行补。

## 七、加载与未来扩展

- 用统一 fetch 封装读取（如 `loadJson('products')`），未来可整体替换为
  真实 API（/api/products 等），组件与 utils 不重写。
- 新增场景/产品：刀刀只向对应 JSON 追加记录，老吴无需改组件即可渲染。
- 刀刀更新 JSON 后，老吴重新 `npm run build` 部署（静态数据的已知取舍）。
