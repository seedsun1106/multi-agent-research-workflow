# Multi-Agent Research Workflow

> 由人类决策者带三个 AI Agent，将竞品研究、场景评分、用户画像和数据契约组合成 Personal Agent 推荐平台原型的协作系统资料库。

本仓库收录当前已提供的**全部有效项目资产**：系统架构、角色规则与模板、正本核验、异常与 badcase、交付核验、流程重构历史案例、图示以及可复现的泳道图脚本。

## 1. 项目定位

本项目不是「用三个 Agent 写一份竞品分析」。竞品分析只是证据生产层，完整的系统链路是：

```text
用户场景与画像需求
  → 单产品证据报告
  → 品类与对比口径
  → 场景格值 / 便捷度
  → 综合分与敏感性
  → T/D/W 画像加权
  → JSON 数据契约
  → 构建与运行时核验
  → 五页签交互展示
```

四个角色的边界：

| 角色 | 权力 | 明确不能做 |
|---|---|---|
| 种子（人类决策者） | 需求发起、争议口径与最终拍板 | 不承担具体执行 |
| 小峰（调度） | 预检、派单、状态台账、终检与汇报 | 不生产内容，不代用户拍板 |
| 刀刀（竞品分析） | 检索、分析、分类、评分、画像数据件与规则资产 | 不把缺证据写成事实，不静默改争议口径 |
| 老吴（全栈实现） | 界面开发、构建部署、运行核验与运维恢复 | 不改推荐逻辑，不改写或编造评测数据 |

## 2. 当前状态与真实性边界

请先阅读 [STATUS.md](STATUS.md)。最重要的四条：

1. 当前主链为 **JSON 直驱**；历史方案中的 `Excel → JSON` 路径未实际跑通。
2. `docs/proposals/visualization-bridge-v0.1.md` 是 **v0.1 待审草案**，不是现行主链，也不代表新增了一个可视化 Agent。
3. Vue3 平台已有「可构建、可运行、可访问的本地原型」核验记录，但**本仓库尚未收录 Vue3 工程源码**，也不宣称公网上线或生产级平台。
4. 当前没有真实用户采纳率、满意度或推荐有效性数据。

数字口径按核验文档：17 款报告覆盖中，**12 份正本在当前库内，另 5 份登记在主线成果库**；35 款品类目录、66 行分类矩阵、生活／工作各 21 款评分。

## 3. 文档导航

| 内容 | 路径 |
|---|---|
| 当前架构基线 | [docs/architecture/project-overview-v1.0.md](docs/architecture/project-overview-v1.0.md) |
| 研究侧数字正本核验 | [docs/evidence/research-verification-v1.0.md](docs/evidence/research-verification-v1.0.md) |
| 链路 3 交付程度核验 | [docs/evidence/frontend-delivery-verification-v1.0.md](docs/evidence/frontend-delivery-verification-v1.0.md) |
| 异常与 badcase 精华 | [docs/quality/badcase-review-v1.0.md](docs/quality/badcase-review-v1.0.md) |
| 可视化桥草案 | [docs/proposals/visualization-bridge-v0.1.md](docs/proposals/visualization-bridge-v0.1.md) |
| 完整文档索引 | [docs/README.md](docs/README.md) |
| 角色规则（历史版本） | [docs/roles/README.md](docs/roles/README.md) |
| 流程重构历史案例 | [docs/legacy/2026-11-04/README.md](docs/legacy/2026-11-04/README.md) |
| 后续材料补齐清单 | [docs/planning/material-completion-checklist.md](docs/planning/material-completion-checklist.md) |

## 4. 复现泳道图与报告

工具位于 `tools/swimlane/`。Python 3.10+ 用于生成 SVG 与 HTML，Node.js 18+ 加 `sharp` 用于导出 PNG。

```bash
cd tools/swimlane
python gen_swimlane.py
python build_report.py
python gen_chains.py
python build_report2.py
npm install
npm run render
```

生成结果全部写入 `tools/swimlane/out/`（已被 Git 忽略）：

- `swimlane.svg` / `swimlane.png`：V2 主泳道图
- `L1.svg` / `L2.svg` / `L3.svg`：三条业务链路
- `swimlane-refactor-report.html`：泳道图诊断与 V2 方案
- `three-chains-report.html`：三条链路拆解报告

## 5. 仓库校验

```bash
python tools/verify_repo.py
```

预期输出为 `PASS: repository checks passed.`；若发现本机绝对路径、凭据样式、私有 IP、缺失文件或损坏的相对链接，会以非零退出码结束。

## 6. 未收录内容

以下材料不是项目成果，明确排除：

- 面试手册、目标公司 JD 与个人面试策略
- WorkBuddy 本地记忆、剪贴板截图和流水线状态
- `node_modules/`、临时切片、预览图与生成缓存
- 未提供的 Vue3 工程源码、完整数据正本和真实用户反馈

后续补齐产品源码时，建议放在独立产品仓库，或在本仓库新增 `app/` 并补充构建与部署说明，不要改写历史文档来伪装成现行实现。
