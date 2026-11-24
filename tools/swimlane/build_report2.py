# -*- coding: utf-8 -*-
import os
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = SCRIPT_DIR / "out"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def load(p):
    s = open(p, encoding="utf-8").read()
    return s.replace('width="', 'data-w="', 1).replace('viewBox="0 0 ', 'viewBox="0 0 ', 1)

def inline(p):
    s = open(p, encoding="utf-8").read()
    # 去掉固定宽高，改为自适应
    import re
    m = re.search(r'<svg[^>]*>', s)
    head = m.group(0)
    new = re.sub(r'\s(width|height)="\d+"', '', head, count=2)
    new = new.replace('<svg', '<svg width="100%" style="height:auto"')
    return s.replace(head, new, 1)

L1 = inline(str(OUTPUT_DIR / "L1.svg"))
L2 = inline(str(OUTPUT_DIR / "L2.svg"))
L3 = inline(str(OUTPUT_DIR / "L3.svg"))

OVERVIEW = '''<svg viewBox="0 0 1040 300" width="100%" style="height:auto" font-family="Microsoft YaHei, PingFang SC, sans-serif">
<defs><marker id="ov" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#3d4a5c"/></marker></defs>
<rect x="30" y="90" width="220" height="100" rx="10" fill="#EEF2F9" stroke="#4A6785" stroke-width="1.4"/>
<text x="140" y="122" text-anchor="middle" font-size="15" font-weight="700" fill="#23394F">L1 单产品分析</text>
<text x="140" y="146" text-anchor="middle" font-size="12" fill="#5d6b7d">刀刀 · 一份产品一份报告</text>
<text x="140" y="166" text-anchor="middle" font-size="12" fill="#5d6b7d">产物：FC-3 + 成果库记录</text>

<rect x="390" y="90" width="220" height="100" rx="10" fill="#EEF2F9" stroke="#4A6785" stroke-width="1.4"/>
<text x="500" y="122" text-anchor="middle" font-size="15" font-weight="700" fill="#23394F">L2 多竞品对比</text>
<text x="500" y="146" text-anchor="middle" font-size="12" fill="#5d6b7d">刀刀 · 召回 + 分层 + 场景矩阵</text>
<text x="500" y="166" text-anchor="middle" font-size="12" fill="#5d6b7d">产物：FC-4 + Excel</text>

<rect x="750" y="90" width="220" height="100" rx="10" fill="#EAF3EE" stroke="#2E6B4F" stroke-width="1.4"/>
<text x="860" y="122" text-anchor="middle" font-size="15" font-weight="700" fill="#23394F">L3 交互界面实现</text>
<text x="860" y="146" text-anchor="middle" font-size="12" fill="#5d6b7d">老吴 · Vue3 + 静态 JSON</text>
<text x="860" y="166" text-anchor="middle" font-size="12" fill="#5d6b7d">产物：dist + 部署说明</text>

<line x1="252" y1="140" x2="382" y2="140" stroke="#3d4a5c" stroke-width="1.6" marker-end="url(#ov)"/>
<text x="317" y="128" text-anchor="middle" font-size="12" fill="#9A6B12">成果库召回</text>
<text x="317" y="162" text-anchor="middle" font-size="11.5" fill="#7b8798">（不重新检索）</text>

<line x1="612" y1="140" x2="742" y2="140" stroke="#3d4a5c" stroke-width="1.6" marker-end="url(#ov)"/>
<text x="677" y="128" text-anchor="middle" font-size="12" fill="#9A6B12">Excel + 字段契约</text>
<text x="677" y="162" text-anchor="middle" font-size="11.5" fill="#7b8798">（唯一数据源）</text>

<line x1="860" y1="192" x2="860" y2="240" stroke="#2E6B4F" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#ov)"/>
<text x="880" y="222" font-size="12" fill="#2E6B4F">公示链接 → 终端用户（只读）</text>

<text x="30" y="46" font-size="13" font-weight="700" fill="#23394F">三条链路是串联的：前一条的产物就是后一条的输入</text>
<text x="30" y="70" font-size="12" fill="#7b8798">任何一条缺产物，下一条就必须回头补，这是现在最大的隐性返工点</text>
</svg>'''

STEPS_L1 = [
    ("N1", "① 种子", "提出分析需求：指定产品 X", "用户诉求", "原始需求", "B1"),
    ("B1", "② 小峰", "判定任务类型（日常指令 / 工作任务）", "原始需求", "路由结论", "B2 / B3"),
    ("B2", "② 小峰", "直接回应日常指令", "更名、闲聊", "简短回复", "结束①"),
    ("B3", "② 小峰", "派单 FC-1：对象 + 模板 + 深度", "路由结论", "派单卡", "D1"),
    ("D1", "③ 刀刀", "品类锚定：查目录 → 成果库召回 → 锚定卡", "派单卡 + 品类目录", "【品类锚定卡】", "D2 / A2"),
    ("A2", "① 种子", "选择品类（仅歧义时介入）", "锚定卡候选", "品类选择", "D2"),
    ("D2", "③ 刀刀", "四层采集：官方 / 数据 / 专业 / 大众", "锚定卡", "原始素材", "D3"),
    ("D3", "③ 刀刀", "双源交叉验证 + 打统一信源标签", "原始素材", "带标签事实", "D4"),
    ("D4", "③ 刀刀", "产出垂直模板报告（12 子项 / 可持续性 / 可迁移）+ 八区块自检", "带标签事实", "FC-3 报告", "B7"),
    ("B7", "② 小峰", "终检三点：模板结构 / 信源层级 / 幻觉标注", "FC-3", "通过 or 退回意见", "S9 / D4"),
    ("S9", "① 种子", "拍板：采纳 / 退回 / 待裁", "终检通过件", "拍板结论", "B8 / D4 / 挂账"),
    ("B8", "② 小峰", "落库：成果库 + 台账 + 版本行", "定稿件", "可召回记录", "S12"),
    ("S12", "① 种子", "确认归档", "台账条目", "——", "结束②"),
]

STEPS_L2 = [
    ("N1", "① 种子", "提出对比需求（一组产品 / 一个选型场景）", "用户诉求", "对比清单雏形", "B2"),
    ("B2", "② 小峰", "判断成果库是否已有同类单产品报告", "清单雏形", "是 / 否", "D1 / 补 L1"),
    ("—", "③ 刀刀", "缺几个补几个：先走 L1 补齐", "缺失产品名", "单产品报告", "D1"),
    ("D1", "③ 刀刀", "召回竞品清单（成果库取数，禁止实时拼接）", "清单雏形", "锁定名单", "A2"),
    ("A2", "① 种子", "确认竞品清单", "锁定名单", "确认结论", "B3"),
    ("B3", "② 小峰", "派单 FC-2：横向对比模板 + 分组要求", "确认名单", "派单卡", "D3"),
    ("D3", "③ 刀刀", "树状分层：形态 × 场景，每组 3–5（仅 >5 个启动）", "派单卡", "分组方案", "D4"),
    ("D4", "③ 刀刀", "组内对比：功能矩阵 / 护城河 / 定位图", "分组方案", "组内对比表", "D5"),
    ("D5", "③ 刀刀", "组间对比：3–5 句说清本质差异", "组内对比表", "组间结论", "D6"),
    ("D6", "③ 刀刀", "全局格局判断 + 1 张格局树图", "组间结论", "格局判断", "D7"),
    ("D7", "③ 刀刀", "场景化矩阵 12 子项 × N（读场景分类模板对齐口径）", "格局判断", "FC-4 对比报告", "B7"),
    ("B7", "② 小峰", "终检三点", "FC-4", "通过 or 退回", "S9 / D7"),
    ("S9", "① 种子", "拍板：采纳 / 退回", "终检通过件", "拍板结论", "B8"),
    ("B8", "② 小峰", "落库 + 按字段契约导出 Excel", "定稿件", "Excel（L3 唯一数据源）", "S12"),
    ("S12", "① 种子", "确认导出", "Excel + 报告", "——", "结束 · 交 L3"),
]

STEPS_L3 = [
    ("N1", "① 种子", "提出实现需求：给其他用户看的交互页", "业务目标", "需求说明", "B2"),
    ("B2", "② 小峰", "派单五要素：对象 / 原型 + Token / 数据源 / 规范 / DoD", "需求说明", "开发派单", "W4"),
    ("S3", "① 种子", "上传输入五件套：原型 HTML、Excel、字段契约、结构文案、场景分类模板", "定稿数据", "沙箱 upload/", "W4"),
    ("W4", "③ 老吴", "验料：五要素与文件是否齐全", "开发派单 + upload/", "齐全 / 缺料清单", "W5 / 回小峰"),
    ("W5", "③ 老吴", "初始化工程 + 完整读原型（确认 7 模块无缺漏）", "原型 HTML", "工程骨架", "W6"),
    ("W6", "③ 老吴", "写转换脚本 xlsx→JSON（按字段契约，数值原样）", "Excel + 契约", "src/data/*.json", "W7"),
    ("W7", "③ 老吴", "搭组件 + utils 纯函数（权重读 weights.json）", "JSON + Token", "页面与计算逻辑", "W8"),
    ("W8", "③ 老吴", "自测：build + 探活 + 多视口 / 空态", "工程", "可交付版本", "B9"),
    ("B9", "② 小峰", "终检：对照 DoD + 产品规则核对", "可交付版本", "通过 or 退回", "S10 / W8"),
    ("S10", "① 种子", "批准交付 + 部署说明（本地 / 内网常驻）", "终检通过件", "批准", "W11"),
    ("W11", "③ 老吴", "交付 dist 静态产物（沙箱不常驻）", "批准", "dist + 说明", "U12"),
    ("U12", "④ 终端用户", "打开页面：选场景 → 看推荐 → 自查", "公示链接", "使用反馈", "结束"),
]

INTERFACES = [
    ("FC-1 派单卡", "小峰 → 刀刀", "编号、分析对象、所用模板、深度要求", "缺深度要求时，刀刀 会按默认全量输出，Token 成本翻倍"),
    ("品类锚定卡", "刀刀 → 种子", "候选品类 + 置信度、同类清单、代表产品", "这是唯一强制打断用户的点，别在别处再加确认"),
    ("FC-3 报告 + 成果库记录", "刀刀 → 小峰 → 种子", "垂直模板报告、信源标签、版本行", "L2 的召回全靠它，没有版本行就无法判断是否过期"),
    ("FC-4 报告 + Excel", "刀刀 → 小峰 → 老吴", "横向对比表、场景矩阵、按契约整理的数据表", "L3 的唯一数据源；报告与 Excel 不一致，前端就会打脸"),
    ("输入五件套", "种子 → 老吴", "原型 HTML、Excel、字段契约 V1.0、结构文案、场景分类模板", "缺一件老吴就得停工，规则要求先确认不硬做"),
    ("权重 weights.json", "随 Excel 转换生成", "画像系数 T/D/W、各维度权重", "刀刀 校准权重只能改 Excel 重转，不能改代码"),
    ("dist + 部署说明", "老吴 → 种子 → 终端用户", "静态产物、部署步骤", "沙箱不常驻，最终部署必须回本地 / 内网"),
]

GAPS = [
    ("数据交付没有责任人",
     "刀刀 能力表 12 项全部是「分析类」（锚定、采集、验证、评估、推荐、改模板），没有「按字段契约产出结构化 Excel」这一项。但 老吴 的派单五要素里，数据源明确写着「刀刀产出的 Excel」。</br>结果：L2 结束时导出的 Excel，规则上没人负责。",
     "在刀刀能力表加第 13 项「数据交付：按《字段契约》输出 xlsx（含场景矩阵页、权重页）」；或在 L2 落库步明确该动作由谁执行、由谁校验。"),
    ("「召回」其实是「重读」",
     "规则写「成果库召回同类产品，禁止实时搜索拼接」，但单产品报告是自然语言文本，不是结构化行。召回后仍要通读一遍才能填对比矩阵。",
     "L1 结束时同时落一行结构化记录（同一套字段契约）。L2 直接读行，只对缺失字段回读原文。否则 L2 的工作量是 L1 的 N 倍。"),
    ("契约校验没有卡点",
     "小峰 的能力是调度与初筛（结构 / 信源 / 幻觉标注），不具备校验 Excel 是否符合字段契约的能力；老吴 才是能发现字段异常的人，但他发现时已经在写转换脚本了。",
     "在 L3 的 W4「验料」这一步显式加上「字段契约符合性检查」，失败直接回小峰 并退回刀刀 重导，不进入编码。"),
    ("场景分类模板是三处共用口径",
     "L2 的分组、刀刀 的 12 子项、老吴 的前端展示，都依赖同一份场景分类模板。它现在没有版本号，也没有指定维护人。",
     "给模板加版本号，随 Excel 一起传；前端页面底部展示所用模板版本（MethodNote 模块正好放）。"),
    ("终端用户是断头路",
     "L3 的第四方（终端用户）只能看，没有任何反馈回路。用户发现某个产品结论错了，这条信息回不到 E1 记录，也就进不了规则演化。",
     "加一条虚线：U12 → E1（用户纠错记录）。不必做成完整流程，一个「报错」入口即可。"),
    ("L1 与 L2 的编号体系会打架",
     "现在两边都用 N1/N3/S9 这套编号。同一个人同时看两张图时，会以为 N3 是同一个节点。",
     "用 L1-01、L2-01 这样的前缀，或干脆只保留 FC 编号做锚点，其余按阶段命名（接入 / 取数 / 分析 / 质检 / 落库）。"),
]

def rows(data, n=6):
    out = []
    for r in data:
        cells = "".join(f'<td class="{ "code" if i in (0,) else ("lane" if i==1 else ("mut" if i in (3,4) else ""))}">{c}</td>' for i, c in enumerate(r))
        out.append(f"<tr>{cells}</tr>")
    return "\n".join(out)

iface_rows = "\n".join(f'<tr><td><b>{a}</b></td><td class="lane">{b}</td><td>{c}</td><td class="mut">{d}</td></tr>' for a,b,c,d in INTERFACES)
gap_cards = "\n".join(f'<div class="card warn"><h3 style="margin-top:0">{i+1}. {a}</h3><p style="margin:8px 0">{b}</p><p style="margin:8px 0"><b>建议：</b>{c}</p></div>' for i,(a,b,c) in enumerate(GAPS))

HTML = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>三条链路：单产品分析 → 多竞品对比 → 交互界面</title>
<style>
  :root{--ink:#23394F;--green:#2E6B4F;--red:#B4462F;--amber:#9A6B12;--line:#DDE2E8;--mut:#6B7887;--bg:#FBFAF7}
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--ink);font-family:"Microsoft YaHei","PingFang SC","Hiragino Sans GB",system-ui,sans-serif;line-height:1.78}
  .wrap{max-width:1280px;margin:0 auto;padding:56px 32px 100px}
  header{border-bottom:3px solid var(--ink);padding-bottom:22px;margin-bottom:34px}
  .kicker{font-size:12.5px;letter-spacing:.22em;color:var(--amber);font-weight:700;margin-bottom:12px}
  h1{margin:0 0 12px;font-size:31px;line-height:1.35;letter-spacing:-.4px}
  .lede{margin:0;color:#41505f;font-size:15.5px;max-width:940px}
  .meta{margin-top:16px;font-size:12.5px;color:var(--mut)}
  .meta span{margin-right:18px}
  h2{font-size:19.5px;margin:54px 0 6px;padding-left:12px;border-left:5px solid var(--green)}
  h2 .no{color:var(--amber);font-size:13px;font-weight:700;letter-spacing:.14em;display:block;margin-bottom:2px}
  h3{font-size:15.5px;margin:24px 0 8px;color:#31465c}
  p{margin:10px 0}
  .card{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px 20px;margin:14px 0}
  .warn{background:#FDF9F0;border-left:4px solid var(--amber)}
  .good{background:#F3F8F4;border-left:4px solid var(--green)}
  .bad{background:#FDF6F4;border-left:4px solid var(--red)}
  table{width:100%;border-collapse:collapse;margin:12px 0 6px;font-size:13.5px;background:#fff;border:1px solid var(--line)}
  th{background:#EEF1F5;text-align:left;font-weight:700;font-size:12.5px;color:#31465c;padding:9px 11px;border-bottom:2px solid var(--line);white-space:nowrap}
  td{padding:8px 11px;border-bottom:1px solid #EDF0F3;vertical-align:top}
  tr:last-child td{border-bottom:none}
  tbody tr:nth-child(even){background:#FAFBFC}
  .code{font-family:Consolas,Monaco,monospace;font-size:12.5px;color:var(--amber);font-weight:700;white-space:nowrap}
  .lane{white-space:nowrap;font-size:12.5px;color:#41505f}
  .mut{color:var(--mut);font-size:12.5px}
  .diagram{background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px;overflow-x:auto;margin:16px 0}
  .diagram svg{display:block;min-width:980px;height:auto}
  .cap{font-size:12.5px;color:var(--mut);margin-top:4px}
  footer{margin-top:60px;padding-top:18px;border-top:1px solid var(--line);font-size:12.5px;color:var(--mut)}
  b,strong{color:#1c2c3d}
  .tag{display:inline-block;background:#EEF1F5;border-radius:4px;padding:1px 8px;font-size:11.5px;color:#41505f;margin-right:6px}
</style></head><body><div class="wrap">

<header>
  <div class="kicker">链路拆解 · 三条流程不是一条</div>
  <h1>单产品分析 → 多竞品对比 → 交互界面：三条链路各自用到什么</h1>
  <p class="lede">你现在要交的最终产物是"给其他用户用的交互界面"，但它不是长在沙滩上的——它消费的是多竞品对比导出的数据，而多竞品对比又消费单产品分析的成果库。三条链路串起来才成立，任何一环缺产物，下一环就得回头补。</p>
  <div class="meta"><span>依据：刀刀 V1.4 / 小峰 V1.0 / 老吴 V1.3 指令原文</span><span>泳道：种子 / 小峰 / 刀刀 / 老吴 / 终端用户</span></div>
</header>

<h2><span class="no">OVERVIEW</span>三者的关系</h2>
<div class="diagram">{{OVERVIEW}}</div>
<p class="cap">实线 = 产物传递；虚线 = 交付给最终读者。中间那条「Excel + 字段契约」是全链路最脆的一环，后面会重点讲。</p>

<h2><span class="no">LINK 01</span>单产品竞品分析：用到哪条链</h2>
<p><b>一句话：</b>小峰 开路 → 刀刀 取数与成稿 → 小峰 质检 → 种子 拍板 → 落进成果库。这条链是唯一「从零产生事实」的链路，其余两条都在复用它的产物。</p>
<div class="diagram">{{L1}}</div>
<p class="cap">13 个节点，3 条泳道。要点：品类锚定是唯一强制打断用户的点；四层采集与双源验证不能合并成一步，否则信源标签会失真。</p>
<table><thead><tr><th>编号</th><th>泳道</th><th>动作</th><th>输入</th><th>输出</th><th>下一步</th></tr></thead><tbody>
{{S1}}
</tbody></table>

<h2><span class="no">LINK 02</span>多竞品场景化对比：用到哪条链</h2>
<p><b>一句话：</b>召回（不是重搜）→ 用户确认名单 → 分层 → 组内 / 组间 / 全局 → 场景矩阵 → 导出 Excel。这条链的关键是<b>第一格</b>：素材从成果库来，不从搜索来。</p>
<div class="diagram">{{L2}}</div>
<p class="cap">15 个节点。要点：「仅 &gt;5 个才分层」是刀刀的树状规则，≤5 个直接出对比表，图上已合并进分层节点；场景矩阵必须读场景分类模板，否则前端展示与报告口径会打架。</p>
<table><thead><tr><th>编号</th><th>泳道</th><th>动作</th><th>输入</th><th>输出</th><th>下一步</th></tr></thead><tbody>
{{S2}}
</tbody></table>

<h2><span class="no">LINK 03</span>交互界面实现：用到哪条链</h2>
<p><b>一句话：</b>派单五要素 → 上传五件套 → 验料 → 实现 → 自测 → 终检 DoD → 批准 → dist → 终端用户。这条链不产生任何内容，只做「忠实渲染」。</p>
<div class="diagram">{{L3}}</div>
<p class="cap">12 个节点，4 条泳道。终端用户单独一条道且只读——这很重要，它提醒你：界面上出现的每个数字，来源都在 L2 的 Excel 里，老吴 无权改写。</p>
<table><thead><tr><th>编号</th><th>泳道</th><th>动作</th><th>输入</th><th>输出</th><th>下一步</th></tr></thead><tbody>
{{S3}}
</tbody></table>

<h2><span class="no">INTERFACE</span>三条链之间到底传什么</h2>
<p>链路串不起来，八成是交接物没定义清楚。把下面这张表当成「接口卡」逐条落进三份指令里，图就不会再乱。</p>
<table><thead><tr><th>交接物</th><th>方向</th><th>内容</th><th>为什么关键</th></tr></thead><tbody>
{{IFACE}}
</tbody></table>

<h2><span class="no">GAP</span>现在这套规则里，六处接不上</h2>
<p>下面这些不是画得对不对的问题，是<b>规则文本本身没写清</b>——图只是把它暴露出来了。</p>
{{GAPS}}

<h2><span class="no">NEXT</span>建议的动作顺序</h2>
<div class="card good">
<ol>
  <li><b>先定字段契约的产出方。</b>刀刀 能力表加第 13 项（数据交付），或明确 L2 落库步由谁出 Excel。这一条不定，L3 永远靠"临时凑"。</li>
  <li><b>把 Excel 的两个页签写死：</b>场景矩阵页（12 子项 × N 产品）+ 权重页（T/D/W 系数与各维度权重）。老吴 的 weights.json 直接由权重页转出。</li>
  <li><b>在 L3 加一道契约校验</b>（W4 验料），失败退回刀刀 重导，不进入编码。</li>
  <li><b>给场景分类模板加版本号</b>，随 Excel 传，页面底部展示。</li>
  <li><b>补一条用户纠错入口</b>（U12 → E1），让终端用户的反馈能回流到规则演化。</li>
</ol>
</div>

<h2><span class="no">TODO</span>还需要你确认</h2>
<div class="card warn">
<ol>
  <li><b>老吴是否每次都必经</b>：我按「要交付交互页才走 L3」画的。若每个任务都出页面，L3 应并入主流程而非支线。</li>
  <li><b>L2 的 Excel 由谁导</b>：刀刀 手工整理，还是老吴 写脚本从报告反解？前者符合「数据真实性归刀刀」，后者会违反「老吴不改写数据」。</li>
  <li><b>终端用户是否需要登录/权限</b>：纯静态 dist 是公开的；若要区分用户，L3 就要引入后端，链路会多一跳。</li>
</ol>
</div>

<footer>三链路拆解 · 与《泳道图诊断与重构 V2》配套使用：V2 是一次任务的调度全景，本页把「刀刀执行」「老吴实现」两格分别展开成子链路。</footer>
</div></body></html>"""

HTML = (HTML.replace("{{OVERVIEW}}", OVERVIEW)
            .replace("{{L1}}", L1).replace("{{L2}}", L2).replace("{{L3}}", L3)
            .replace("{{S1}}", rows(STEPS_L1)).replace("{{S2}}", rows(STEPS_L2)).replace("{{S3}}", rows(STEPS_L3))
            .replace("{{IFACE}}", iface_rows).replace("{{GAPS}}", gap_cards))

report_path = OUTPUT_DIR / "three-chains-report.html"
report_path.write_text(HTML, encoding="utf-8")
print("written", os.path.getsize(report_path), "bytes")
