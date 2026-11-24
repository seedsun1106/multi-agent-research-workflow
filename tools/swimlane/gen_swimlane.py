# -*- coding: utf-8 -*-
"""生成三 Agent 协作泳道图 V2（历史重构版）SVG。"""
import math
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = SCRIPT_DIR / "out"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

LANE_X = [90, 470, 850, 1230, 1620]
LANE_W = [380, 380, 380, 380, 190]
LANE_TITLE = ["① 种子 · 用户（拍板）", "② 小峰 · 群管家（调度 / 质检）",
              "③ 刀刀 · 竞品分析师（内容）", "④ 老吴 · 全栈开发（实现）",
              "旁注 · 异常与规则"]
ROW_Y = lambda i: 160 + 105 * (i - 1)
H = 48
DH = 66

NODES = {}
def N(nid, lane, row, slot, w, kind, lines):
    lx = LANE_X[lane]
    if lane == 4:
        cx = lx + 95 + {"l": -60, "c": 0, "r": 60}[slot]
    else:
        cx = lx + {"l": 100, "c": 190, "r": 280}[slot]
    cy = ROW_Y(row)
    h = DH if kind == "dec" else H
    NODES[nid] = dict(id=nid, lane=lane, cx=cx, cy=cy, w=w, h=h, kind=kind, lines=lines)

# lane 0 种子
N("s1", 0, 1, "c", 240, "act", ["N1 提出需求 / 指令"])
N("s3", 0, 3, "c", 210, "act", ["澄清回复", "（补充信息）"])
N("s5", 0, 5, "c", 210, "act", ["选择品类", "（凭锚定卡）"])
N("s9", 0, 9, "c", 240, "act", ["拍板：批准 / 退回 / 待裁"])
N("s9b", 0, 10, "c", 170, "act", ["P4 挂账", "（暂停 · 结束）"])
N("s12", 0, 12, "c", 220, "end", ["确认公示交付件", "（结束）"])
# lane 1 小峰
N("b2", 1, 2, "c", 172, "dec", ["是工作任务吗？"])
N("b2e", 1, 1, "c", 150, "end", ["直接回应", "（结束）"])
N("b3", 1, 3, "l", 180, "act", ["预检三段", "复述 / 澄清 / 越界拦截"])
N("b3d", 1, 3, "r", 164, "dec", ["需求清晰吗？"])
N("b4", 1, 4, "c", 250, "act", ["派单 FC-1", "对象 + 模板 + 要求"])
N("b8", 1, 8, "l", 180, "act", ["交接核对 N6", "FC-2 + 版本行"])
N("b8d", 1, 8, "r", 164, "dec", ["终检通过吗？"])
N("b11", 1, 11, "c", 250, "act", ["落库 N8", "INDEX + 台账 + 镜像"])
# lane 2 刀刀
N("d5", 2, 5, "c", 250, "act", ["品类锚定", "目录→归档→锚定卡"])
N("d6", 2, 6, "l", 180, "act", ["执行循环 N4", "三级递进 + 检索"])
N("d7", 2, 7, "c", 250, "act", ["产出 FC-3", "+ 八区块自检 R1"])
N("d8", 2, 8, "c", 200, "act", ["退回修正（≤2 次）"])
# lane 3 老吴
N("w10", 3, 10, "c", 250, "act", ["实现 + 转换", "xlsx→JSON 契约核对"])
# lane 4 旁注
N("x1", 4, 6, "c", 178, "act", ["N5 异常处置", "熔断 / 升级 / 入档"])
N("x2", 4, 8, "c", 178, "act", ["E1 驳回记录", "F-xx + 复盘件"])
N("x3", 4, 10, "c", 178, "act", ["E2→E5 规则演化", "四步闭环 · 跨任务"])


def R(n):
    n = NODES[n]
    return n["cx"] - n["w"] / 2, n["cy"] - n["h"] / 2, n["cx"] + n["w"] / 2, n["cy"] + n["h"] / 2


def bottom(n, dx=0):
    x0, y0, x1, y1 = R(n)
    return (NODES[n]["cx"] + dx, y1)


def top(n, dx=0):
    x0, y0, x1, y1 = R(n)
    return (NODES[n]["cx"] + dx, y0)


def right(n, dy=0):
    x0, y0, x1, y1 = R(n)
    return (x1, NODES[n]["cy"] + dy)


def left(n, dy=0):
    x0, y0, x1, y1 = R(n)
    return (x0, NODES[n]["cy"] + dy)


EDGES = []
def E(pts, label="", style="solid", lpos=0.5, loff=(0, -7)):
    EDGES.append(dict(pts=pts, label=label, style=style, lpos=lpos, loff=loff))

# 主流程
E([bottom("s1"), (280, 265), left("b2")])
E([bottom("b2"), top("b2e")], "日常指令", "solid", 0.55, (46, 4))
E([bottom("b2"), bottom("b2"), (660, 330), (570, 330), top("b3")], "工作任务", "solid", 0.45, (-44, -2))
E([right("b3"), left("b3d")])
E([top("b3d"), top("b3d"), (750, 304), (280, 304), top("s3")], "不清晰", "solid", 0.42, (-6, -6))
E([right("s3"), left("b3")], "澄清后重述", "solid", 0.45, (0, -9))
E([bottom("b3d"), bottom("b3d"), (750, 428), (660, 428), top("b4")], "清晰")
E([bottom("b4"), bottom("b4"), (660, 522), (1040, 522), top("d5")], "派单（四要素）")
E([left("d5", -13), right("s5", -13)], "有歧义 · 请选", "solid", 0.45)
E([right("s5", 13), left("d5", 13)], "已选定", "solid", 0.45)
E([bottom("d5"), bottom("d5"), (1040, 638), (950, 638), top("d6")])
E([right("d6", -12), left("x1", -12)], "触发异常", "dashed", 0.3, (0, -8))
E([left("x1", 12), right("d6", 12)], "处置后继续", "dashed", 0.72, (0, 9))
E([bottom("d6"), bottom("d6"), (950, 744), (1040, 744), top("d7")], "正常产出")
E([bottom("d7", -40), bottom("d7"), (1000, 836), (570, 836), top("b8")], "交接（FC-3 + 回报）")
E([right("b8"), left("b8d")])
E([right("b8d"), left("d8")], "否 · 退回")
E([right("d8"), left("x2")], "记录", "dashed", 0.55)
E([bottom("x2"), top("x3")], "同类退回≥2", "dashed", 0.5, (6, 0))
E([bottom("d8", 40), top("d7", 60)], "修改后重交", "solid", 0.45, (56, 0))
E([bottom("b8d"), bottom("b8d"), (750, 946), (280, 946), top("s9")], "是 · 通过", "solid", 0.74, (0, -8))
E([top("s9", -80), (200, 958), (570, 958), bottom("b8")], "退回 · 返工", "dashed", 0.16, (-8, -9))
E([right("s9"), (1430, 1000), top("w10")], "批准 · 按需实现", "solid", 0.6)
E([bottom("s9"), top("s9b")], "待裁", "dashed", 0.5, (32, 2))
E([bottom("w10"), bottom("w10"), (1430, 1154), (660, 1154), top("b11")], "交付数据 / 产物", "solid", 0.65)
E([bottom("b11"), bottom("b11"), (660, 1260), (280, 1260), top("s12")], "公示", "solid", 0.5)

# ---------- 输出 SVG ----------
W = 1850
svg = []
svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 1400" width="{W}" height="1400" font-family="Microsoft YaHei, PingFang SC, Hiragino Sans GB, sans-serif">')
svg.append('''<defs>
<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
  <path d="M 0 0 L 10 5 L 0 10 z" fill="#3d4a5c"/></marker>
<marker id="arg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
  <path d="M 0 0 L 10 5 L 0 10 z" fill="#8a6a2f"/></marker>
</defs>''')
svg.append(f'<rect x="0" y="0" width="{W}" height="1400" fill="#ffffff"/>')

# 阶段带 + 泳道底
PHASES = [(1, 1, "① 接入"), (2, 4, "② 路由"), (5, 8, "③ 分析"), (9, 9, "④ 拍板"), (10, 10, "⑤ 实现"), (11, 12, "⑥ 落库与交付")]
for i, (l, ll, name) in enumerate([(0, 0, LANE_TITLE[0]), (1, 1, LANE_TITLE[1]), (2, 2, LANE_TITLE[2]), (3, 3, LANE_TITLE[3]), (4, 4, LANE_TITLE[4])]):
    x = LANE_X[l]
    w = LANE_W[l]
    fill = "#FBFCFE" if l % 2 == 0 else "#F4F7FB"
    if l == 4:
        fill = "#FDF7EE"
    svg.append(f'<rect x="{x}" y="112" width="{w}" height="1300" fill="{fill}" stroke="#dde4ee"/>')
    svg.append(f'<text x="{x + w/2}" y="92" font-size="15" font-weight="700" fill="#23394F" text-anchor="middle">{name}</text>')

# 阶段标签（左栏）
for (r1, r2, name) in PHASES:
    y1 = ROW_Y(r1) - 34
    y2 = ROW_Y(r2) + 34
    svg.append(f'<line x1="76" y1="{y1}" x2="76" y2="{y2}" stroke="#c9d3e0" stroke-width="2"/>')
    svg.append(f'<text x="46" y="{(y1+y2)/2}" font-size="13" fill="#7b8798" text-anchor="middle" transform="rotate(-90 46 {(y1+y2)/2})">{name}</text>')

# 节点
for n in NODES.values():
    x0, y0, x1, y1 = R(n["id"])
    w, h = x1 - x0, y1 - y0
    if n["kind"] == "dec":
        pts = f'{n["cx"]},{y0} {x1},{n["cy"]} {n["cx"]},{y1} {x0},{n["cy"]}'
        svg.append(f'<polygon points="{pts}" fill="#EAF0F8" stroke="#5B7392" stroke-width="1.4"/>')
    else:
        rx = 22 if n["kind"] == "end" else 6
        if n["lane"] == 4:
            fill, stroke = "#FFF9EE", "#C9A227"
        elif n["kind"] == "end":
            fill, stroke = "#E8F1EA", "#2E6B4F"
        else:
            fill, stroke = "#EEF2F9", "#4A6785"
        dash = ' stroke-dasharray="5 3"' if n["lane"] == 4 else ''
        svg.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.3"{dash}/>')
    lines = n["lines"]
    fs = 13 if len(lines) == 1 else 12.5
    if len(lines) == 1:
        svg.append(f'<text x="{n["cx"]}" y="{n["cy"]+4.5}" font-size="{fs}" fill="#1f2b3a" text-anchor="middle">{lines[0]}</text>')
    else:
        for i, t in enumerate(lines):
            yy = n["cy"] + (-8 if i == 0 else 13)
            fw = ' font-weight="600"' if i == 0 else ''
            svg.append(f'<text x="{n["cx"]}" y="{yy}" font-size="{12.5 if i==0 else 11.5}" fill="{"#1f2b3a" if i==0 else "#5d6b7d"}" text-anchor="middle"{fw}>{t}</text>')

# 连线
def poly(pts):
    d = f"M {pts[0][0]} {pts[0][1]}"
    for p in pts[1:]:
        d += f" L {p[0]} {p[1]}"
    return d

segments = []
for e in EDGES:
    pts = [p for p in e["pts"]]
    # 去重相邻重复点
    clean = [pts[0]]
    for p in pts[1:]:
        if abs(p[0] - clean[-1][0]) > 0.01 or abs(p[1] - clean[-1][1]) > 0.01:
            clean.append(p)
    color = "#C9832B" if e["style"] == "dashed" else "#3d4a5c"
    mk = "arg" if e["style"] == "dashed" else "ar"
    da = ' stroke-dasharray="6 4"' if e["style"] == "dashed" else ''
    svg.append(f'<path d="{poly(clean)}" fill="none" stroke="{color}" stroke-width="1.4"{da} marker-end="url(#{mk})"/>')
    for i in range(len(clean) - 1):
        segments.append((clean[i], clean[i + 1], e))
    if e["label"]:
        # 沿路径找标签点
        total = sum(math.dist(clean[i], clean[i + 1]) for i in range(len(clean) - 1))
        target = total * e["lpos"]
        acc = 0
        for i in range(len(clean) - 1):
            sl = math.dist(clean[i], clean[i + 1])
            if acc + sl >= target or i == len(clean) - 2:
                t = (target - acc) / sl if sl else 0
                lx = clean[i][0] + (clean[i + 1][0] - clean[i][0]) * t + e["loff"][0]
                ly = clean[i][1] + (clean[i + 1][1] - clean[i][1]) * t + e["loff"][1]
                break
            acc += sl
        tw = len(e["label"]) * 12.2 + 10
        svg.append(f'<rect x="{lx - tw/2}" y="{ly - 13}" width="{tw}" height="18" rx="4" fill="#ffffff" fill-opacity="0.92"/>')
        svg.append(f'<text x="{lx}" y="{ly}" font-size="11.5" fill="{"#9A6B12" if e["style"]=="dashed" else "#3d4a5c"}" text-anchor="middle">{e["label"]}</text>')

# 图例
lg_y = 1360
svg.append(f'<text x="90" y="{lg_y}" font-size="12" fill="#5d6b7d">图例：</text>')
svg.append(f'<line x1="150" y1="{lg_y-4}" x2="196" y2="{lg_y-4}" stroke="#3d4a5c" stroke-width="1.4" marker-end="url(#ar)"/>')
svg.append(f'<text x="202" y="{lg_y}" font-size="12" fill="#3d4a5c">主流程</text>')
svg.append(f'<line x1="290" y1="{lg_y-4}" x2="336" y2="{lg_y-4}" stroke="#C9832B" stroke-width="1.4" stroke-dasharray="6 4" marker-end="url(#arg)"/>')
svg.append(f'<text x="342" y="{lg_y}" font-size="12" fill="#9A6B12">异常 / 退回 / 记录（不打断主流程）</text>')
svg.append(f'<text x="700" y="{lg_y}" font-size="12" fill="#5d6b7d">判断节点用菱形，动作写「动词 + 对象」，跨泳道连线标注交接物</text>')
svg.append('</svg>')

(OUTPUT_DIR / "swimlane.svg").write_text("\n".join(svg), encoding="utf-8")
print(f"written {OUTPUT_DIR / 'swimlane.svg'}")

# ---------- 自检 ----------
issues = []
ids = list(NODES)
for i in range(len(ids)):
    for j in range(i + 1, len(ids)):
        a, b = R(ids[i]), R(ids[j])
        if a[0] < b[2] - 0.5 and b[0] < a[2] - 0.5 and a[1] < b[3] - 0.5 and b[1] < a[3] - 0.5:
            issues.append(f"节点重叠: {ids[i]} / {ids[j]}")

def seg_rect(p, q, rr, pad=2):
    x0, y0, x1, y1 = rr[0] + pad, rr[1] + pad, rr[2] - pad, rr[3] - pad
    if abs(p[1] - q[1]) < 0.5:
        y = p[1]
        if not (y0 < y < y1):
            return False
        lo, hi = min(p[0], q[0]), max(p[0], q[0])
        return lo < x1 and hi > x0
    if abs(p[0] - q[0]) < 0.5:
        x = p[0]
        if not (x0 < x < x1):
            return False
        lo, hi = min(p[1], q[1]), max(p[1], q[1])
        return lo < y1 and hi > y0
    return False

def inside(pt, rr, pad=4):
    return rr[0]-pad <= pt[0] <= rr[2]+pad and rr[1]-pad <= pt[1] <= rr[3]+pad

for (p, q, e) in segments:
    for nid in ids:
        rr = R(nid)
        if inside(p, rr) or inside(q, rr):
            continue
        if seg_rect(p, q, rr):
            issues.append(f"连线穿节点: {nid}  ←段 {p}->{q}")

print("节点数:", len(NODES), "连线数:", len(EDGES))
print("自检问题:", len(issues))
for s in issues[:40]:
    print("  -", s)
