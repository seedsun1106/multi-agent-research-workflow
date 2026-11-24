# 泳道图复现工具

本目录用于复现历史流程图和 HTML 报告，不负责生成推荐平台业务代码。

## 依赖

- Python 3.10+，标准库即可
- Node.js 18+
- npm 依赖：`sharp`

## 运行

在仓库根目录执行：

```bash
cd tools/swimlane
python gen_swimlane.py
python build_report.py
python gen_chains.py
python build_report2.py
npm install
npm run render
```

或在任意目录直接执行脚本的绝对路径；所有输出都写入本目录下的 `out/`，不依赖当前工作目录。

## 输出

| 文件 | 说明 |
|---|---|
| `out/swimlane.svg` / `.png` | 2026-11-04 V2 主泳道图 |
| `out/L1.svg` / `.png` | 链路 1：单产品竞品分析 |
| `out/L2.svg` / `.png` | 链路 2：多竞品场景化对比 |
| `out/L3.svg` / `.png` | 链路 3：交互界面实现 |
| `out/swimlane-refactor-report.html` | 泳道图诊断与 V2 方案 |
| `out/three-chains-report.html` | 三条链路拆解报告 |

## 口径提示

这些图表生成于后续架构核验之前，包含 `Excel → JSON` 等早期设想。它们是流程治理的历史案例，不代表现行数据链；权威口径见根目录 `STATUS.md`。

`gen_chains.py` 与 `gen_swimlane.py` 会打印节点数、连线数及几何自检结果。自检问题数为 0 才表示当前布局没有节点重叠或连线穿框；若修改坐标后出现非零结果，应先修图再发布。
