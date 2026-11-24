# 2026-11-04 流程重构历史案例

> [!WARNING]
> 本目录是**历史方案**。其中 `Excel`、`xlsx → JSON`、`输入五件套` 等表述来自当时的设计拆解，后续核验确认现行主链为 **JSON 直驱**，`Excel → JSON` 路径未实际跑通。请以根目录 `STATUS.md` 为准。

| 文件 | 内容 |
|---|---|
| [swimlane-refactor-report.html](swimlane-refactor-report.html) | 原泳道图诊断、七类问题、V2 重构、18 步步骤表、9 个判断节点与 Mermaid 草稿 |
| [three-chains-report.html](three-chains-report.html) | L1 单产品分析、L2 多竞品对比、L3 交互实现的链路拆解与接口卡 |

对应图像位于 `../../../assets/legacy/`：

- `original-workflow-v1.0.png`：原始流程走查图
- `swimlane-refactored-v2.png`：V2 重构泳道图
- `chain-1-single-product.png`、`chain-2-comparison.png`、`chain-3-interface.png`：三条链路图

这些材料仍有价值，因为它们记录了「识别真问题 → 重构信息架构 → 暴露规则缺口」的过程；但不得作为现行数据链或生产实现证据。
