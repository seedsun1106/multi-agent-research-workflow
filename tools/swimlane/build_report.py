# -*- coding: utf-8 -*-
import io
import os
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = SCRIPT_DIR / "out"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
svg = (OUTPUT_DIR / "swimlane.svg").read_text(encoding="utf-8")
# 去掉 svg 的固定宽高，改为自适应
svg = svg.replace('width="1850" height="1400"', 'width="100%" preserveAspectRatio="xMidYMin meet"', 1)

ROWS_STEP = [
    ("N1", "① 种子", "提出需求 / 指令", "用户诉求", "原始需求", "B1"),
    ("B1", "② 小峰", "判定任务类型（日常指令 / 工作任务）", "原始需求", "路由结论", "B2 / B3"),
    ("B2", "② 小峰", "直接回应日常指令", "更名、闲聊、确认", "简短回复", "结束①"),
    ("B3", "② 小峰", "预检三段：复述 / 澄清 / 越界拦截", "工作任务", "复述 + 澄清问题 + 路由建议", "B4 / A1 / 结束④"),
    ("A1", "① 种子", "澄清回复", "澄清问题", "补充信息", "B3"),
    ("B4", "② 小峰", "派发 FC-1 派单（编号 + 对象 + 模板 + 要求）", "路由结论", "派单卡", "D1"),
    ("D1", "③ 刀刀", "完成品类锚定（目录 → 归档 → 锚定卡）", "派单卡 + 品类目录", "【品类锚定卡】", "D2 / A2"),
    ("A2", "① 种子", "选择品类", "锚定卡候选", "品类选择", "D2"),
    ("D2", "③ 刀刀", "执行分析循环（三级递进 + 检索 + R5 回读）", "锚定卡", "检索结果 + 分析草稿", "D3 / X1"),
    ("X1", "③ 刀刀", "处置运行异常（熔断 / 升级请求 / 入档）", "异常信号", "处置结论", "D2 / B3"),
    ("D3", "③ 刀刀", "产出 FC-3 并做八区块自检 R1", "分析草稿", "结构化产出 + 自检结论", "B5"),
    ("B5", "② 小峰", "核对交接（FC-2 回报 + 版本行）", "FC-3 产出", "交接单", "B6"),
    ("B6", "② 小峰", "终检三点（结构 / 信源 / 幻觉标注）", "交接单", "通过或退回意见", "S1 / D4"),
    ("D4", "③ 刀刀", "执行退回修正（≤2 次）", "退回意见", "修订稿", "D3"),
    ("S1", "① 种子", "拍板：批准 / 退回 / 待裁", "终检通过的产出", "拍板结论", "W1 / D4 / 挂账"),
    ("W1", "④ 老吴", "实现并转换数据（xlsx → JSON，按字段契约）", "开发派单五要素 + Excel + 原型", "dist 产物 + 静态 JSON", "B7"),
    ("B7", "② 小峰", "落库 N8（INDEX + 台账 + 镜像）", "产物", "台账条目 + 交付件", "S2"),
    ("S2", "① 种子", "确认公示交付件", "公示件", "验收确认", "结束②"),
]

ROWS_DEC = [
    ("J1", "是工作任务吗？（更名 / 闲聊 / 简单确认 = 否）", "B3 预检三段", "B2 直接回应 → 结束①"),
    ("J2", "需求是否清晰可执行？", "B4 派单", "A1 澄清回复 → 回 B3"),
    ("J3", "是否越界（不属于竞品分析）？", "告知用户 → 结束④", "继续 B4"),
    ("J4", "品类是否唯一高置信？", "D2 执行循环", "A2 请用户选品类"),
    ("J5", "运行中是否触发异常（超时 / 熔断 / 资料不足）？", "X1 异常处置", "D3 正常产出"),
    ("J6", "终检三点是否通过？", "S1 呈报种子拍板", "D4 退回修正（≤2 次；第 3 次标注未达标后仍呈报）"),
    ("J7", "拍板结论是什么？", "批准 → W1；退回 → D4", "待裁 → P4 挂账（结束③）"),
    ("J8", "是否需要实现交付？", "W1 老吴实现", "B7 直接落库"),
    ("J9", "同类问题退回是否 ≥2 次？", "E1 记录 → E2 模板优化提案", "仅记录，不进主流程"),
]

ROWS_EXC = [
    ("驳回 / 退回", "B6 终检不通过 → D4 退回修正，最多 2 次", "第 3 次标注「未达标」仍交种子拍板，不静默循环"),
    ("资料不全", "D2 检索不到官方信源 → 标【暂无数据】，不编造", "X1 记录后继续，缺项在产出中显性标注"),
    ("平台不可访问", "如实声明「未能获取，已降级」", "升级为协作请求必须先经种子同意"),
    ("超时 / 无响应", "小峰催办 → 仍无响应则挂账", "【待补】当前规则未定义 SLA，需你补一个时限阈值"),
    ("错误 / 驳回记录", "E1 记 F-xx + 检验复盘件（旁注栏）", "同类 ≥2 次触发 E2 模板优化闭环"),
    ("待裁", "P4 挂账（暂停 · 结束）", "不阻塞后续任务，台账留痕"),
]

MERMAID = """flowchart TD
  subgraph L0["① 种子（用户·拍板）"]
    N1["N1 提出需求/指令"]
    A1["澄清回复"]
    A2["选择品类"]
    S1["拍板：批准/退回/待裁"]
    G["P4 挂账（结束）"]
    S2(["确认公示交付件（结束）"])
  end
  subgraph L1["② 小峰（调度·质检）"]
    B1{"是工作任务吗？"}
    B2(["直接回应（结束）"])
    B3["预检三段：复述/澄清/越界拦截"]
    B4["派单 FC-1"]
    B5["交接核对 N6"]
    B6{"终检通过吗？"}
    B7["落库 N8"]
  end
  subgraph L2["③ 刀刀（竞品分析）"]
    D1["品类锚定"]
    D2["执行循环 N4"]
    X1["N5 异常处置"]
    D3["产出 FC-3 + 八区块自检"]
    D4["退回修正 ≤2 次"]
  end
  subgraph L3["④ 老吴（实现）"]
    W1["实现 + xlsx→JSON"]
  end
  N1 --> B1
  B1 -- 日常指令 --> B2
  B1 -- 工作任务 --> B3
  B3 -. 不清晰 .-> A1
  A1 --> B3
  B3 -- 清晰 --> B4
  B4 --> D1
  D1 -. 有歧义 .-> A2
  A2 --> D1
  D1 --> D2
  D2 <-. 异常 .-> X1
  D2 --> D3
  D3 --> B5
  B5 --> B6
  B6 -- 否 --> D4
  D4 --> D3
  B6 -- 是 --> S1
  S1 -- 待裁 --> G
  S1 -- 退回 --> D4
  S1 -- 批准 --> W1
  W1 --> B7
  B7 --> S2
"""

step_rows = "\n".join(
    f'<tr><td class="code">{a}</td><td class="lane">{b}</td><td>{c}</td><td class="mut">{d}</td><td class="mut">{e}</td><td class="code">{f}</td></tr>'
    for a, b, c, d, e, f in ROWS_STEP)
dec_rows = "\n".join(
    f'<tr><td class="code">{a}</td><td>{b}</td><td class="yes">{c}</td><td class="no">{d}</td></tr>'
    for a, b, c, d in ROWS_DEC)
exc_rows = "\n".join(
    f'<tr><td><b>{a}</b></td><td>{b}</td><td class="mut">{c}</td></tr>' for a, b, c in ROWS_EXC)

HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>三 Agent 协作 · 泳道图诊断与重构 V2</title>
<style>
  :root{
    --ink:#23394F; --green:#2E6B4F; --red:#B4462F; --amber:#9A6B12;
    --paper:#F5F2EA; --line:#DDE2E8; --mut:#6B7887; --bg:#FBFAF7;
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--ink);
    font-family:"Microsoft YaHei","PingFang SC","Hiragino Sans GB",system-ui,sans-serif;
    line-height:1.75;-webkit-font-smoothing:antialiased}
  .wrap{max-width:1240px;margin:0 auto;padding:56px 32px 96px}
  header{border-bottom:3px solid var(--ink);padding-bottom:22px;margin-bottom:38px}
  .kicker{font-size:12.5px;letter-spacing:.22em;color:var(--amber);font-weight:700;margin-bottom:12px}
  h1{margin:0 0 12px;font-size:31px;line-height:1.35;letter-spacing:-.4px}
  .lede{margin:0;color:#41505f;font-size:15.5px;max-width:900px}
  .meta{margin-top:18px;font-size:12.5px;color:var(--mut)}
  .meta span{margin-right:18px}
  h2{font-size:19.5px;margin:52px 0 6px;padding-left:12px;border-left:5px solid var(--green)}
  h2 .no{color:var(--amber);font-size:13px;font-weight:700;letter-spacing:.14em;display:block;margin-bottom:2px}
  h3{font-size:15px;margin:26px 0 8px;color:#31465c}
  p{margin:10px 0}
  .card{background:#fff;border:1px solid var(--line);border-radius:10px;padding:18px 22px;margin:16px 0}
  .bad{background:#FDF6F4;border-left:4px solid var(--red)}
  .good{background:#F3F8F4;border-left:4px solid var(--green)}
  .warn{background:#FDF9F0;border-left:4px solid var(--amber)}
  ul,ol{margin:8px 0 8px 4px;padding-left:22px}
  li{margin:6px 0}
  table{width:100%;border-collapse:collapse;margin:14px 0 8px;font-size:13.5px;background:#fff;
    border:1px solid var(--line);border-radius:8px;overflow:hidden}
  th{background:#EEF1F5;text-align:left;font-weight:700;font-size:12.5px;color:#31465c;
    padding:9px 11px;border-bottom:2px solid var(--line);white-space:nowrap}
  td{padding:8px 11px;border-bottom:1px solid #EDF0F3;vertical-align:top}
  tr:last-child td{border-bottom:none}
  tbody tr:nth-child(even){background:#FAFBFC}
  .code{font-family:Consolas,Monaco,monospace;font-size:12.5px;color:var(--amber);font-weight:700;white-space:nowrap}
  .lane{white-space:nowrap;font-size:12.5px;color:#41505f}
  .mut{color:var(--mut);font-size:12.5px}
  .yes{color:var(--green);font-weight:600}
  .no{color:var(--red);font-weight:600}
  .diagram{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px;overflow-x:auto;margin:18px 0}
  .diagram svg{display:block;min-width:1080px;height:auto}
  .cap{font-size:12.5px;color:var(--mut);margin-top:6px}
  .grid2{display:grid;grid-template-columns:1fr 1fr;gap:18px}
  @media (max-width:860px){.grid2{grid-template-columns:1fr}}
  pre{background:#20272F;color:#E8EDF3;padding:16px 18px;border-radius:9px;overflow-x:auto;
    font-size:12.5px;line-height:1.65;font-family:Consolas,Monaco,monospace}
  .pill{display:inline-block;background:#EEF1F5;border-radius:20px;padding:2px 11px;font-size:12px;
    color:#41505f;margin:0 6px 6px 0}
  .ck{list-style:none;padding-left:0}
  .ck li{padding-left:26px;position:relative}
  .ck li:before{content:"□";position:absolute;left:2px;color:var(--green);font-size:15px}
  footer{margin-top:60px;padding-top:18px;border-top:1px solid var(--line);font-size:12.5px;color:var(--mut)}
  b,strong{color:#1c2c3d}
</style>
</head>
<body>
<div class="wrap">

<header>
  <div class="kicker">流程图与泳道图诊断报告</div>
  <h1>三 Agent 协作产出竞品分析：泳道图诊断与重构方案 V2</h1>
  <p class="lede">原图《刀刀-任务全流程与规则整合走查 V1.0》把「任务主流程」和「规则演化体系」压在同一张画布上，导致主线被反复穿越、判断分支藏在线标签里。下面先指出 7 个具体病灶，再给一版按角色分道、按阶段分层的重构图与配套表格。</p>
  <div class="meta">
    <span>依据：原图 + 刀刀 V1.4 / 小峰 V1.0 / 老吴 V1.3 三份指令原文</span>
    <span>泳道：4 条角色 + 1 条旁注</span>
    <span>2026-11-04</span>
  </div>
</header>

<h2><span class="no">PART 01</span>先定位：你的图为什么"看着乱"</h2>
<p>不是画法问题，是<strong>信息架构</strong>问题。原图里同时并存六套编码（N 主流程 / FC 产出件 / P 拍板 / R 规则 / E 演化 / F 记录），并且把两条不同性质的链路叠在了一起。</p>

<div class="card bad">
<ol>
  <li><b>两个体系挤一张画布。</b>「演化回路 | 主流程外侧 · 跨任务生效」（E2→E5）横向压在主流程上方，主流程每根线都要穿过它。它的定位其实是"环外"，却被画成了"另一条道"。</li>
  <li><b>泳道顺序与流程方向拧着。</b>泳道 A（用户/种子）在最下、泳道 B（小峰）在最上、泳道 C（刀刀+老吴）夹在中间。可流程起于用户、终于用户拍板——用户泳道离主链最远，于是出现大量长竖线贯穿全图。</li>
  <li><b>两个角色共用一条道。</b>泳道 C 同时装「刀刀 + 老吴」，但两人的交接（Excel → JSON、字段契约核对）恰恰是图里最需要说清的地方，合并后看不出"谁把什么交给谁"。</li>
  <li><b>判断节点没做成菱形。</b>全图都是矩形，判断藏在连线标签里（越界 / A 清晰 / B 等澄清 / 通过 / 退回 / 第 3 次）。更要紧的是「越界」「锚定落空」「升级请求」这几条虚线<strong>没有落点</strong>，是悬空出口。</li>
  <li><b>同一件事两个编号。</b>终检既是 N7，又牵出 R 系列规则；模板优化既是 E2–E5，又挂"问题清单"。读者必须边读边解码。</li>
  <li><b>结束状态没命名。</b>「办结」「退回修正」「挂账」「收到公示交付件-确认」形状完全一样，看不出哪几个是终点。</li>
  <li><b>记录类动作挂在主链上。</b>E1 错误/驳回记录、监视图刷新、模板优化统筹 直接插在主流程里，让主线看起来有 8 个分叉，实际它们只是旁挂动作。</li>
</ol>
</div>

<h2><span class="no">PART 02</span>重构原则：三条规矩</h2>
<div class="grid2">
  <div class="card good">
    <h3 style="margin-top:0">① 泳道按"谁在做事"排，按流程顺序自上而下</h3>
    <p style="margin:0">① 种子（用户·拍板）→ ② 小峰（调度·质检）→ ③ 刀刀（内容）→ ④ 老吴（实现）。起点角色在最上，终点角色回到最上，纵向主线不打折。</p>
  </div>
  <div class="card good">
    <h3 style="margin-top:0">② 异常与演化，抽到"旁注栏"</h3>
    <p style="margin:0">N5 异常处置、E1 驳回记录、E2–E5 规则演化移到最右侧虚线栏，只保留两个接口（触发 / 回写）。主流程不再被打断。</p>
  </div>
</div>
<div class="card good">
  <h3 style="margin-top:0">③ 图上只留一套编码，其余进附表</h3>
  <p style="margin:0">画布上只保留 <b class="code">N 系列</b>（主流程步号）与 <b class="code">FC 系列</b>（交接物）。P 拍板 / R 规则 / E 演化 / F 记录 全部收进文末附表，图面从"解码"变成"读流程"。</p>
</div>

<h2><span class="no">PART 03</span>重构后的泳道图（V2）</h2>
<div class="diagram">
{{SVG}}
</div>
<p class="cap">实线 = 主流程；虚线 = 异常 / 退回 / 记录（不打断主流程）；菱形 = 判断；圆角框 = 起止状态；最右米色栏 = 旁注（不占主流程）。</p>

<h2><span class="no">PART 04</span>步骤表（18 步 · 可直接落图）</h2>
<table>
<thead><tr><th>编号</th><th>泳道</th><th>动作（动词 + 对象）</th><th>输入</th><th>输出</th><th>下一步</th></tr></thead>
<tbody>
{{STEPS}}
</tbody>
</table>

<h2><span class="no">PART 05</span>判断节点表（每个判断都补齐两个出口）</h2>
<table>
<thead><tr><th>编号</th><th>判断问题（可回答是 / 否）</th><th>是 →</th><th>否 →</th></tr></thead>
<tbody>
{{DECS}}
</tbody>
</table>
<p class="cap">原图里「越界」「锚定落空」「升级请求」这三个悬空出口，已分别归入 J3、J4、J5，各自有了明确去向。</p>

<h2><span class="no">PART 06</span>异常路径（原图最缺的一层）</h2>
<table>
<thead><tr><th>异常类型</th><th>怎么走</th><th>约束 / 备注</th></tr></thead>
<tbody>
{{EXCS}}
</tbody>
</table>

<h2><span class="no">PART 07</span>结束状态统一命名</h2>
<p>
<span class="pill">结束① 日常指令已回应</span>
<span class="pill">结束② 任务办结（已落库并确认）</span>
<span class="pill">结束③ P4 挂账（暂停 · 待裁）</span>
<span class="pill">结束④ 越界拦截（告知用户）</span>
</p>
<p class="mut">四个终点分别命名后，任何一条线走到头都能立刻判断"这件事算完了没有"。</p>

<h2><span class="no">PART 08</span>备用：可直接渲染的 Mermaid 草稿</h2>
<p>如果你后续要在文档或代码仓库里维护这版流程，把下面这段粘进支持 Mermaid 的编辑器即可（泳道用 subgraph 表达，跨道连线就是交接点）。</p>
<pre>{{MERMAID}}</pre>

<h2><span class="no">PART 09</span>复核清单</h2>
<ul class="ck">
  <li>每条泳道都有动作，没有"只挂名不干活"的道</li>
  <li>每个判断都有「是 / 否」两个出口，没有悬空虚线</li>
  <li>跨泳道连线都标了交接物（派单卡 / 锚定卡 / FC-3 / 交接单 / 台账）</li>
  <li>结束状态全部命名（①–④），不与其他动作框混形</li>
  <li>异常与演化动作不在主链上，只通过"触发 / 回写"两个接口进出</li>
  <li>图上只剩 N 与 FC 两套编码，P / R / E / F 已收进附表</li>
</ul>

<h2><span class="no">PART 10</span>还需要你确认的 3 处</h2>
<div class="card warn">
<ol>
  <li><b>N3 → 品类锚定 的交接物</b>：图里我按"派单卡（编号+四要素+P1）"处理。你原图的 FC-1 是否就是这张派单卡？如果 FC 系列另有定义，我改标注。</li>
  <li><b>老吴是否必经</b>：我按"按需支线"画（拍板批准 → 需实现才走 W1）。若竞品分析每次都要出展示页，这条就该改成必经节点。</li>
  <li><b>超时阈值</b>：【待补】三份指令里没有定义"派单多久没响应算超时"。建议给一个值（如 24h 无回应 → 催办，48h → 挂账），否则异常路径这一段永远画不实。</li>
</ol>
</div>

<footer>
  泳道图 V2 · 按「角色分道 + 阶段分层 + 异常旁挂」重构 ｜ 源图：刀刀-任务全流程与规则整合走查-V1.0-20261104.png<br>
  未提供的数值与口径一律标【待补】，未编造任何规则细节。
</footer>

</div>
</body>
</html>
"""

HTML = (HTML.replace("{{SVG}}", svg)
            .replace("{{STEPS}}", step_rows)
            .replace("{{DECS}}", dec_rows)
            .replace("{{EXCS}}", exc_rows)
            .replace("{{MERMAID}}", MERMAID.replace("<", "&lt;").replace(">", "&gt;")))

report_path = OUTPUT_DIR / "swimlane-refactor-report.html"
report_path.write_text(HTML, encoding="utf-8")
print("written", os.path.getsize(report_path), "bytes")
