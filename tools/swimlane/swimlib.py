# -*- coding: utf-8 -*-
"""通用泳道图渲染器：给定 lanes / nodes / edges，输出 SVG，并做重叠与穿框自检。"""
import math

GUTTER = 90
ROW0 = 160
ROW_STEP = 105
NODE_H = 48
DEC_H = 66


class Swim:
    def __init__(self, lanes, name=""):
        """lanes: [(title, width), ...]"""
        self.lanes = lanes
        self.name = name
        self.x = []
        cx = GUTTER
        for t, w in lanes:
            self.x.append(cx)
            cx += w
        self.W = cx + 30
        self.nodes = {}
        self.edges = []

    def row_y(self, r):
        return ROW0 + ROW_STEP * (r - 1)

    def N(self, nid, lane, row, slot, w, kind, lines):
        lw = self.lanes[lane][1]
        off = {"l": 100, "c": lw / 2, "r": lw - 100}[slot]
        h = DEC_H if kind == "dec" else NODE_H
        self.nodes[nid] = dict(id=nid, lane=lane, cx=self.x[lane] + off,
                               cy=self.row_y(row), w=w, h=h, kind=kind, lines=lines)

    def R(self, n):
        n = self.nodes[n]
        return n["cx"] - n["w"] / 2, n["cy"] - n["h"] / 2, n["cx"] + n["w"] / 2, n["cy"] + n["h"] / 2

    def bottom(self, n, dx=0):
        x0, y0, x1, y1 = self.R(n)
        return (self.nodes[n]["cx"] + dx, y1)

    def top(self, n, dx=0):
        x0, y0, x1, y1 = self.R(n)
        return (self.nodes[n]["cx"] + dx, y0)

    def right(self, n, dy=0):
        x0, y0, x1, y1 = self.R(n)
        return (x1, self.nodes[n]["cy"] + dy)

    def left(self, n, dy=0):
        x0, y0, x1, y1 = self.R(n)
        return (x0, self.nodes[n]["cy"] + dy)

    def E(self, pts, label="", style="solid", lpos=0.5, loff=(0, -7), pos=None):
        self.edges.append(dict(pts=list(pts), label=label, style=style, lpos=lpos, loff=loff, pos=pos))

    # ---------- 渲染 ----------
    def render(self, H, phases=(), legend="", subtitle=""):
        svg = []
        W = self.W
        svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
                   f'font-family="Microsoft YaHei, PingFang SC, Hiragino Sans GB, sans-serif">')
        svg.append('''<defs>
<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
  <path d="M 0 0 L 10 5 L 0 10 z" fill="#3d4a5c"/></marker>
<marker id="arg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
  <path d="M 0 0 L 10 5 L 0 10 z" fill="#9A6B12"/></marker>
<marker id="arb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
  <path d="M 0 0 L 10 5 L 0 10 z" fill="#2E6B4F"/></marker>
</defs>''')
        svg.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>')

        lane_h = max([n["cy"] + n["h"] / 2 for n in self.nodes.values()] + [600]) + 46 - 112
        for i, (title, w) in enumerate(self.lanes):
            x = self.x[i]
            fill = "#FBFCFE" if i % 2 == 0 else "#F4F7FB"
            svg.append(f'<rect x="{x}" y="112" width="{w}" height="{lane_h}" fill="{fill}" stroke="#dde4ee"/>')
            svg.append(f'<text x="{x + w/2}" y="92" font-size="15" font-weight="700" fill="#23394F" '
                       f'text-anchor="middle">{title}</text>')

        for (r1, r2, name) in phases:
            y1 = self.row_y(r1) - 34
            y2 = self.row_y(r2) + 34
            svg.append(f'<line x1="76" y1="{y1}" x2="76" y2="{y2}" stroke="#c9d3e0" stroke-width="2"/>')
            svg.append(f'<text x="46" y="{(y1+y2)/2}" font-size="13" fill="#7b8798" text-anchor="middle" '
                       f'transform="rotate(-90 46 {(y1+y2)/2})">{name}</text>')

        for n in self.nodes.values():
            x0, y0, x1, y1 = self.R(n["id"])
            w, h = x1 - x0, y1 - y0
            if n["kind"] == "dec":
                pts = f'{n["cx"]},{y0} {x1},{n["cy"]} {n["cx"]},{y1} {x0},{n["cy"]}'
                svg.append(f'<polygon points="{pts}" fill="#EAF0F8" stroke="#5B7392" stroke-width="1.4"/>')
            else:
                rx = 22 if n["kind"] == "end" else (4 if n["kind"] == "note" else 6)
                if n["kind"] == "end":
                    fill, stroke = "#E8F1EA", "#2E6B4F"
                elif n["kind"] == "note":
                    fill, stroke = "#FFF9EE", "#C9A227"
                elif n["kind"] == "key":
                    fill, stroke = "#EAF3EE", "#2E6B4F"
                else:
                    fill, stroke = "#EEF2F9", "#4A6785"
                dash = ' stroke-dasharray="5 3"' if n["kind"] == "note" else ''
                svg.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
                           f'stroke="{stroke}" stroke-width="1.3"{dash}/>')
            lines = n["lines"]
            if len(lines) == 1:
                fs = min(13, (w - 12) / max(len(lines[0]), 1) * 1.06)
                svg.append(f'<text x="{n["cx"]}" y="{n["cy"]+4.5}" font-size="{fs:.1f}" fill="#1f2b3a" '
                           f'text-anchor="middle">{lines[0]}</text>')
            else:
                for i, t in enumerate(lines):
                    yy = n["cy"] + (-8 if i == 0 else 13)
                    fs = min(12.5, (w - 12) / max(len(t), 1) * 1.06)
                    if i == 0:
                        svg.append(f'<text x="{n["cx"]}" y="{yy}" font-size="{fs:.1f}" fill="#1f2b3a" '
                                   f'text-anchor="middle" font-weight="600">{t}</text>')
                    else:
                        fs = min(11.5, (w - 12) / max(len(t), 1) * 1.1)
                        svg.append(f'<text x="{n["cx"]}" y="{yy}" font-size="{fs:.1f}" fill="#5d6b7d" '
                                   f'text-anchor="middle">{t}</text>')

        segments = []
        for e in self.edges:
            pts = e["pts"]
            clean = [pts[0]]
            for p in pts[1:]:
                if abs(p[0] - clean[-1][0]) > 0.01 or abs(p[1] - clean[-1][1]) > 0.01:
                    clean.append(p)
            color = {"dashed": "#C9832B", "green": "#2E6B4F"}.get(e["style"], "#3d4a5c")
            mk = {"dashed": "arg", "green": "arb"}.get(e["style"], "ar")
            da = ' stroke-dasharray="6 4"' if e["style"] == "dashed" else ''
            svg.append(f'<path d="{"M "+" L ".join(f"{p[0]} {p[1]}" for p in clean)}" fill="none" '
                       f'stroke="{color}" stroke-width="1.4"{da} marker-end="url(#{mk})"/>')
            for i in range(len(clean) - 1):
                segments.append((clean[i], clean[i + 1], e))
            if e["label"] and e.get("pos"):
                lx, ly = e["pos"]
                tw = len(e["label"]) * 12.2 + 10
                svg.append(f'<rect x="{lx - tw/2}" y="{ly - 13}" width="{tw}" height="18" rx="4" '
                           f'fill="#ffffff" fill-opacity="0.94"/>')
                c = {"dashed": "#9A6B12", "green": "#2E6B4F"}.get(e["style"], "#3d4a5c")
                svg.append(f'<text x="{lx}" y="{ly}" font-size="11.5" fill="{c}" text-anchor="middle">{e["label"]}</text>')
            elif e["label"]:
                total = sum(math.dist(clean[i], clean[i + 1]) for i in range(len(clean) - 1))
                target = total * e["lpos"]
                acc = 0
                lx = ly = 0
                for i in range(len(clean) - 1):
                    sl = math.dist(clean[i], clean[i + 1])
                    if acc + sl >= target or i == len(clean) - 2:
                        t = (target - acc) / sl if sl else 0
                        lx = clean[i][0] + (clean[i + 1][0] - clean[i][0]) * t + e["loff"][0]
                        ly = clean[i][1] + (clean[i + 1][1] - clean[i][1]) * t + e["loff"][1]
                        break
                    acc += sl
                tw = len(e["label"]) * 12.2 + 10
                svg.append(f'<rect x="{lx - tw/2}" y="{ly - 13}" width="{tw}" height="18" rx="4" '
                           f'fill="#ffffff" fill-opacity="0.94"/>')
                c = {"dashed": "#9A6B12", "green": "#2E6B4F"}.get(e["style"], "#3d4a5c")
                svg.append(f'<text x="{lx}" y="{ly}" font-size="11.5" fill="{c}" text-anchor="middle">{e["label"]}</text>')

        if legend:
            ly = H - 34
            svg.append(f'<text x="{GUTTER}" y="{ly}" font-size="12" fill="#5d6b7d">图例：{legend}</text>')
        svg.append('</svg>')

        return "\n".join(svg)

    def check(self):
        issues = []
        ids = list(self.nodes)
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                a, b = self.R(ids[i]), self.R(ids[j])
                if a[0] < b[2] - .5 and b[0] < a[2] - .5 and a[1] < b[3] - .5 and b[1] < a[3] - .5:
                    issues.append(f"节点重叠 {ids[i]}/{ids[j]}")
        for e in self.edges:
            pts = [e["pts"][0]]
            for p in e["pts"][1:]:
                if abs(p[0]-pts[-1][0]) > .01 or abs(p[1]-pts[-1][1]) > .01:
                    pts.append(p)
            for i in range(len(pts)-1):
                p, q = pts[i], pts[i+1]
                for nid in ids:
                    rr = self.R(nid)
                    if (rr[0]-4 <= p[0] <= rr[2]+4 and rr[1]-4 <= p[1] <= rr[3]+4) or \
                       (rr[0]-4 <= q[0] <= rr[2]+4 and rr[1]-4 <= q[1] <= rr[3]+4):
                        continue
                    if abs(p[1]-q[1]) < .5:
                        if rr[1] + 2 < p[1] < rr[3] - 2 and min(p[0], q[0]) < rr[2] - 2 and max(p[0], q[0]) > rr[0] + 2:
                            issues.append(f"穿框 {nid} @{p}->{q}")
                    elif abs(p[0]-q[0]) < .5:
                        if rr[0] + 2 < p[0] < rr[2] - 2 and min(p[1], q[1]) < rr[3] - 2 and max(p[1], q[1]) > rr[1] + 2:
                            issues.append(f"穿框 {nid} @{p}->{q}")
        return issues
