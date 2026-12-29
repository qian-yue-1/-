# -*- coding: utf-8 -*-
"""v18：③ 主校区放大并完整显示（contain 不裁切）、新校区缩小右移；全页补文字（联网核对官网口径）。"""
import os, random, math
from PIL import Image, ImageDraw, ImageFont

S = 2
W, H = 1292, 1825
CW_, CH_ = W * S, H * S
PLAN = r"D:\可视化\image.png"
OUT = os.environ.get("OUT") or r"C:\Users\Lenovo\Doubao\chats\2026-12-29\new-chat-16\安工程-信息图-完成稿.png"

PAPER = (239, 217, 204)
_bg = os.environ.get("BG")
if _bg:
    PAPER = tuple(int(_bg[i:i + 2], 16) for i in (0, 2, 4))
CARD = tuple(min(255, c + 10) for c in PAPER)
INK = (42, 36, 32)
INK2 = (104, 92, 84)
RED = (131, 55, 42)
CLAY = (188, 143, 122)
SAND = tuple(max(0, c - 18) for c in PAPER)
RULE = tuple(max(0, c - 40) for c in PAPER)
MUTE = tuple(max(0, c - 26) for c in PAPER)

SER = "C:/Windows/Fonts/NotoSerifSC-VF.ttf"
SAN = "C:/Windows/Fonts/NotoSansSC-VF.ttf"
SANSB = "C:/Windows/Fonts/msyhbd.ttc"


def F(path, size, weight=None):
    try:
        f = ImageFont.truetype(path, int(size))
    except Exception:
        f = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", int(size))
    if weight:
        try:
            f.set_variation_by_name(weight)
        except Exception:
            pass
    return f


def u(v):
    return int(round(v * S))


img = Image.new("RGB", (CW_, CH_), PAPER)
d = ImageDraw.Draw(img)
M = 56
RIGHT = W - 56

random.seed(11)
for _ in range(24000):
    x, y = random.randint(0, CW_ - 1), random.randint(0, CH_ - 1)
    v = random.randint(-4, 4)
    p = img.getpixel((x, y))
    img.putpixel((x, y), (max(0, min(255, p[0] + v)), max(0, min(255, p[1] + v)),
                          max(0, min(255, p[2] + v))))


def line(x0, y0, x1, y1, color=RULE, w=1):
    d.line([(u(x0), u(y0)), (u(x1), u(y1))], fill=color, width=max(1, u(w)))


# ================= 背景装饰：双线框 + 回纹四角 + 页眉山水 + 底缘水波 =================
SHADE = lambda k: tuple(max(0, c - k) for c in PAPER)

# 整页双线框
d.rectangle([u(16), u(16), u(W - 16), u(H - 16)], outline=SHADE(34), width=u(1))
d.rectangle([u(22), u(22), u(W - 22), u(H - 22)], outline=SHADE(18), width=u(1))


def meander(cx, cy, size, sx=1, sy=1, color=None):
    """回纹（希腊钥匙）单元，sx/sy 决定朝向"""
    color = color or SHADE(48)
    path = [(0, 1), (0, 0), (1, 0), (1, 0.72), (0.28, 0.72), (0.28, 0.28),
            (0.72, 0.28), (0.72, 0.5), (0.45, 0.5)]
    pts = [(cx + sx * a * size, cy + sy * b * size) for a, b in path]
    d.line([(u(x), u(y)) for x, y in pts], fill=color, width=u(1.4))


for (cx, cy, sx, sy) in ((30, 30, 1, 1), (W - 30, 30, -1, 1), (30, H - 30, 1, -1), (W - 30, H - 30, -1, -1)):
    meander(cx, cy, 46, sx, sy)

# 整页暗纹：回纹钩 / 云纹卷 / 水波，大尺度稀疏平铺（只在留白与卡片间隙露出）
def _glyph(kind, cx, cy, sz, color):
    if kind == 0:      # 回纹钩
        pts = [(cx, cy + sz), (cx, cy), (cx + sz, cy), (cx + sz, cy + sz * 0.66),
               (cx + sz * 0.34, cy + sz * 0.66), (cx + sz * 0.34, cy + sz * 0.28),
               (cx + sz * 0.7, cy + sz * 0.28)]
        d.line([(u(a), u(b)) for a, b in pts], fill=color, width=u(1))
    elif kind == 1:    # 云纹卷
        r = sz * 0.42
        d.arc([u(cx), u(cy), u(cx + 2 * r), u(cy + 2 * r)], start=20, end=300, fill=color, width=u(1))
        d.arc([u(cx + r * 0.95), u(cy + r * 0.35), u(cx + 2.1 * r), u(cy + r * 1.5)],
              start=200, end=520, fill=color, width=u(1))
        d.line([(u(cx + 2 * r), u(cy + r * 1.55)), (u(cx + sz), u(cy + r * 1.55))], fill=color, width=u(1))
    else:              # 水波
        pts = []
        for i in range(0, 13):
            f = i / 12.0
            pts.append((cx + sz * f, cy + sz * 0.4 + 2.2 * math.sin(f * 2 * math.pi)))
        d.line([(u(a), u(b)) for a, b in pts], fill=color, width=u(1))


_step, _sz = 62, 26
_row = 0
_yy = 60
while _yy < 1790:
    _col = 0
    _xx = 48
    while _xx < 1250:
        _rr = min(1.0, (((_xx - 646) / 646.0) ** 2 + ((_yy - 912) / 912.0) ** 2) ** 0.5)
        _glyph(0, _xx, _yy, _sz, SHADE(int(5 + 9 * _rr)))
        _xx += _step
        _col += 1
    _yy += _step
    _row += 1

# 两侧竖向水波云纹（双线）
for side, bx in ((0, 34), (1, 1258)):
    for k in range(2):
        pts = []
        y = 60
        while y <= 1762:
            pts.append((u(bx + k * 3.2 + 2.6 * math.sin(y / 34.0 + k * 1.6)), u(y)))
            y += 3
        d.line(pts, fill=SHADE(24), width=u(1))


# 页眉下的回纹饰带
_bx = M
while _bx < RIGHT - 14:
    pts = [(_bx, 190), (_bx, 180), (_bx + 13, 180), (_bx + 13, 187),
           (_bx + 4, 187), (_bx + 4, 183.5), (_bx + 9.5, 183.5)]
    d.line([(u(a), u(b)) for a, b in pts], fill=SHADE(28), width=u(1))
    _bx += 17
d.line([(u(M), u(194)), (u(RIGHT), u(194))], fill=SHADE(16), width=u(1))

# ⑧ 右侧空白的山水小景（赭山 + 江面 + 拱桥）
VX0, VX1, VBY = 604, 1014, 1752
for k, ht in enumerate((14, 28)):
    pts = []
    x = VX0
    while x <= VX1:
        f = (x - VX0) / float(VX1 - VX0)
        yy = VBY - ht - 18 * math.sin(math.pi * f) - 4 * math.sin(f * 6.2 + k)
        pts.append((u(x), u(yy)))
        x += 4
    d.line(pts, fill=SHADE(22 + k * 9), width=u(1))
_bx0, _bx1 = 900, 986
_pts = []
for t in range(0, 33):
    f = t / 32.0
    _pts.append((u(_bx0 + (_bx1 - _bx0) * f), u(VBY - 18 * math.sin(math.pi * f))))
d.line(_pts, fill=SHADE(36), width=u(1.2))
d.line([(u(_bx0 - 5), u(VBY)), (u(_bx1 + 5), u(VBY))], fill=SHADE(28), width=u(1))
for i in range(3):
    yy = VBY - 6 - i * 5
    _p = []
    x = VX0 - 10
    while x <= VX1 + 12:
        _p.append((u(x), u(yy + 1.6 * math.sin(x / 26.0 + i))))
        x += 3
    d.line(_p, fill=SHADE(14), width=u(1))

for _tx in (648, 700, 968):
    _ty = VBY - 7
    d.line([(u(_tx), u(_ty)), (u(_tx), u(_ty - 7))], fill=SHADE(38), width=u(1.1))
    for _dx, _dy, _r in ((0, -12, 7.5), (-6.5, -7.5, 5.5), (6.5, -7.5, 5.5), (0, -20, 5.5)):
        d.ellipse([u(_tx + _dx - _r), u(_ty + _dy - _r), u(_tx + _dx + _r), u(_ty + _dy + _r)],
                  outline=SHADE(26), width=u(1))

# 页脚回纹带
_bx = M
while _bx < RIGHT - 11:
    pts = [(_bx, 1766), (_bx, 1759), (_bx + 9, 1759), (_bx + 9, 1764),
           (_bx + 3, 1764), (_bx + 3, 1761.5), (_bx + 6.5, 1761.5)]
    d.line([(u(a), u(b)) for a, b in pts], fill=SHADE(26), width=u(1))
    _bx += 12


def section_mark(sy):
    """板块编号左侧的小菱形刻度"""
    p = [(M - 16, sy + 6), (M - 12, sy + 10), (M - 16, sy + 14), (M - 20, sy + 10), (M - 16, sy + 6)]
    d.line([(u(a), u(b)) for a, b in p], fill=SHADE(50), width=u(1))


def box(x0, y0, x1, y1, fill=None, outline=RULE, w=1, r=0):
    if r:
        d.rounded_rectangle([u(x0), u(y0), u(x1), u(y1)], radius=u(r), fill=fill,
                            outline=outline, width=max(1, u(w)))
    else:
        d.rectangle([u(x0), u(y0), u(x1), u(y1)], fill=fill, outline=outline,
                    width=max(1, u(w)))


def text(x, y, s, size, color=INK, font=SAN, weight=None, anchor="la", track=0):
    f = F(font, size * S, weight)
    if track == 0:
        d.text((u(x), u(y)), s, font=f, fill=color, anchor=anchor)
    else:
        cx = x
        for ch in s:
            d.text((u(cx), u(y)), ch, font=f, fill=color, anchor=anchor)
            cx += size + track


def tw(s, size, font=SAN, weight=None):
    return d.textlength(s, font=F(font, size * S, weight)) / S


def para(x, y, s, size, color=INK2, font=SAN, lead=1.7, maxw=180):
    cur, buf, yy = 0, "", y
    for ch in s:
        w = tw(ch, size, font)
        if cur + w > maxw:
            text(x, yy, buf, size, color, font)
            yy += size * lead
            cur, buf = 0, ""
        buf += ch
        cur += w
    if buf:
        text(x, yy, buf, size, color, font)
    return yy + size * lead


plan = Image.open(PLAN).convert("RGB")
plan = plan.point(lambda v: min(255, int((v - 128) * 1.22 + 128 + 6)))
PW, PH = plan.size


def pc(fx0, fy0, fx1, fy1):
    return plan.crop((int(fx0 * PW), int(fy0 * PH), int(fx1 * PW), int(fy1 * PH)))


def paste_contain(im, x0, y0, x1, y1, bg=None):
    bw, bh = u(x1 - x0), u(y1 - y0)
    sw, sh = im.size
    k = min(bw / sw, bh / sh)
    im2 = im.resize((max(1, int(sw * k)), max(1, int(sh * k))), Image.LANCZOS)
    if bg:
        d.rectangle([u(x0), u(y0), u(x1), u(y1)], fill=bg)
    img.paste(im2, (u(x0) + (bw - im2.size[0]) // 2, u(y0) + (bh - im2.size[1]) // 2))


# ================= 报头 =================
em = Image.open(r"C:\Users\Lenovo\Doubao\chats\2026-12-29\new-chat-16\emblem_official.png").convert("RGB")
em = em.resize((u(96), u(94)), Image.LANCZOS)
a = em.convert("L").point(lambda v: 0 if v > 236 else min(255, int((236 - v) * 6)))
em.putalpha(a)
img.paste(em, (u(M - 4), u(64)), em)
text(M + 100, 56, "安徽工程大学", 42, INK, SER, "Bold")
text(M + 100, 110, "校园文化叙事可视化", 21, RED, SAN, None, track=2)
text(M + 100, 142, "一校两区、以工为主：1935 年办学，2010 年更名大学，共两个校区", 14, INK2, SAN)
text(RIGHT - 4, 62, "信息图形设计 · 课程作业", 12, INK2, SAN, anchor="ra")
text(RIGHT - 4, 84, "作者：朱丽倩 ｜ 学号 3230608216", 12, INK2, SAN, anchor="ra")
text(RIGHT - 4, 106, "指导教师：冯白帆", 12, INK2, SAN, anchor="ra")
text(RIGHT - 4, 128, "2026.12 ｜ 1292 × 1825 px", 11, CLAY, SAN, anchor="ra")
line(M, 172, RIGHT, 172, RED, 1.2)

# ================= ① 关键指标 =================
y, h = 232, 104
text(M, y - 2, "①  关键指标", 13, RED, SAN, None, track=1)
text(RIGHT, y + 1, "截至 2026 年 8 月底 · 校方口径", 11, INK2, SAN, anchor="ra")
cw = (W - 2 * M - 5 * 12) / 6.0
KPI = [("22000", "余人", "全日制本科生", "占在校生 88%"),
       ("3100", "余人", "研究生（含留学生）", "含来华留学生"),
       ("1800", "余人", "教职工", "高级职称 600 余人"),
       ("60", "余个", "本科专业", "国家级 19 · 省级 29"),
       ("600", "余人", "其中高级职称", "省级以上人才 190 余人次"),
       ("19", "个", "教学机构", "另设继续教育学院")]
for i, (num, unit, lab, micro) in enumerate(KPI):
    x0 = M + i * (cw + 12)
    box(x0, y + 18, x0 + cw, y + h - 4, CARD, RULE, 1)
    text(x0 + 12, y + 24, lab, 11, INK2, SAN)
    text(x0 + 12, y + 42, num, 28, RED, SANSB)
    text(x0 + 12 + tw(num, 28, SANSB) + 4, y + 54, unit, 11, INK2, SAN)
    text(x0 + 12, y + 78, micro, 9, CLAY, SAN)

# ================= ② 区位关系 =================
y, h = 348, 200
text(M, y - 2, "②  同城两区的位置关系", 13, RED, SAN, None, track=1)
text(RIGHT, y + 1, "不画示意地图：缩到 380 px 宽的地图必然糊，且易被误读为真实测距", 10, CLAY, SAN, anchor="ra")
bx0, by0, bx1, by1 = M, y + 18, M + 368, y + 190
box(bx0, by0, bx1, by1, CARD, RULE, 1)
text(bx0 + 12, by0 + 10, "同城两区 · 位置关系", 11, INK2, SAN)
text(bx1 - 12, by0 + 10, "芜湖市", 9, CLAY, SAN, anchor="ra")
ay = by0 + 80
line(bx0 + 30, ay, bx1 - 30, ay, (203, 189, 175), 1)
n1, n2 = bx0 + 92, bx1 - 92
for k in range(int(n1 + 10), int(n2) - 4, 9):
    d.line([(u(k), u(ay)), (u(min(k + 5, n2 - 6)), u(ay))], fill=RED, width=u(1))
text((n1 + n2) / 2, ay - 20, "同城", 8.5, CLAY, SAN, anchor="ma")
for px in (n1, n2):
    d.ellipse([u(px - 5), u(ay - 5), u(px + 5), u(ay + 5)], fill=RED)
    d.ellipse([u(px - 9), u(ay - 9), u(px + 9), u(ay + 9)], outline=CLAY, width=u(1))
text(n1, ay - 46, "校本部", 12, INK, SAN, anchor="ma")
text(n1, ay - 30, "主校区 · 历史存量", 8.5, INK2, SAN, anchor="ma")
text(n1, ay + 14, "北京中路 8 号", 9, RED, SAN, anchor="ma")
text(n2, ay - 46, "国际工程师学院", 11, INK, SAN, anchor="ma")
text(n2, ay - 30, "2020 启用 · 增量", 8.5, INK2, SAN, anchor="ma")
text(n2, ay + 14, "赤铸山东路 100 号", 9, RED, SAN, anchor="ma")
line(bx0 + 24, by0 + 106, bx1 - 24, by0 + 106, (226, 214, 202), 1)
text((bx0 + bx1) / 2, by0 + 112, "两区合计 1700 余亩", 12, INK, SANSB, anchor="ma")
text((bx0 + bx1) / 2, by0 + 133, "在校生 25100 人（本科 22000 + 研究生 3100）", 8.5, INK2, SAN, anchor="ma")
text((bx0 + bx1) / 2, by0 + 150, "两区直线距离无官网出处，本页不标公里数", 8.5, CLAY, SAN, anchor="ma")

x2 = M + 386
text(x2, y + 14, "两区并置不是并列，而是", 16.5, INK, SER, "SemiBold")
text(x2, y + 37, "“历史存量 + 增量未来”的时间关系。", 16.5, INK, SER, "SemiBold")
for i, s in enumerate(("一校两区", "以工为主", "支撑产业", "服务地方")):
    wid = tw(s, 10.5) + 18
    box(x2 + i * (wid + 9), y + 66, x2 + i * (wid + 9) + wid, y + 85, None, CLAY, 1, 11)
    text(x2 + i * (wid + 9) + 9, y + 70, s, 10.5, RED, SAN)
box(x2, y + 94, RIGHT, y + 128, (240, 230, 219), None, 0)
d.rectangle([u(x2), u(y + 94), u(x2 + 3), u(y + 128)], fill=RED)
text(x2 + 14, y + 100, "本页读法：先看格局（③）→ 再看人（④⑤）→ 最后看学科（⑦）", 11.5, INK, SAN)
text(x2 + 14, y + 116, "三个层次各占一种图形，互不替代；两页同交时本页为“现状与人群”页。", 10, INK2, SAN)
# 时间轴
TY = y + 168
line(x2 + 10, TY, RIGHT - 10, TY, (203, 189, 175), 1)
NODES = [(0.02, "1935", "办学起点"), (0.28, "2003", "硕士授予"), (0.52, "2010", "更名大学"), (0.78, "2020", "新校区启用")]
for fx, yr, ev in NODES:
    px = x2 + 12 + fx * (RIGHT - x2 - 24)
    text(px, TY - 24, yr, 10.5, RED, SANSB, anchor="ma")
    text(px, TY - 12, ev, 8.5, INK2, SAN, anchor="ma")
    d.ellipse([u(px - 3.5), u(TY - 3.5), u(px + 3.5), u(TY + 3.5)], fill=RED)
text(RIGHT - 10, TY + 6, "校史四节点", 8.5, CLAY, SAN, anchor="ra")

# ================= ③ 双校区平面图 =================
y, h = 560, 452
text(M, y - 2, "③  双校区：一个校园，两套空间逻辑", 13, RED, SAN, None, track=1)
text(RIGHT, y + 1, "左｜校本部（主校区）　右｜国际工程师学院校区　两图非同一比例尺，不作面积与距离换算", 10, CLAY, SAN, anchor="ra")

IX0, IX1 = M, M + 444
paste_contain(pc(0.012, 0.190, 0.612, 0.828), IX0, y + 14, IX1, y + 444, bg=PAPER)
box(IX0, y + 14, IX1, y + 444, None, (255, 255, 255), 2)
box(IX0 + 10, y + 24, IX0 + 96, y + 48, RED, None, 0)
text(IX0 + 18, y + 29, "校本部", 11.5, (250, 243, 236), SAN)

NX0, NX1 = IX1 + 14, IX1 + 14 + 250
paste_contain(pc(0.625, 0.192, 0.988, 0.548), NX0, y + 14, NX1, y + 284, bg=PAPER)
box(NX0, y + 14, NX1, y + 284, None, (255, 255, 255), 2)
box(NX0 + 10, y + 24, NX0 + 132, y + 48, RED, None, 0)
text(NX0 + 18, y + 29, "国际工程师学院", 11.5, (250, 243, 236), SAN)
text(NX0, y + 294, "四分区：教学 / 科研 / 孵化 / 生活", 9.5, INK, SAN)
text(NX0, y + 308, "方格路网，先规划后建楼；", 9.5, INK, SAN)
text(NX0, y + 322, "图文信息中心 2020.9 启用。", 9.5, INK, SAN)
for i, s in enumerate(("教学", "科研", "孵化", "生活")):
    zx = NX0 + (i % 2) * 127
    zy = y + 344 + (i // 2) * 50
    box(zx, zy, zx + 123, zy + 42, None, RULE, 1)
    text(zx + 61.5, zy + 15, s, 10, INK2, SAN, anchor="ma")

DX0, DX1 = NX1 + 14, NX1 + 14 + 230
box(DX0, y + 14, DX1, y + 444, CARD, RULE, 1)
text(DX0 + 12, y + 24, "新校区数据", 10, INK2, SAN)
DD = [("532", "亩", "占地"), ("23.38", "万㎡", "建筑面积"), ("7000", "人", "办学容量")]
for i, (v, unit, lab) in enumerate(DD):
    yy = y + 46 + i * 58
    text(DX0 + 12, yy, lab, 9.5, INK2, SAN)
    text(DX0 + 12, yy + 13, v, 21, RED, SANSB)
    text(DX0 + 14 + tw(v, 21, SANSB), yy + 24, unit, 9.5, INK2, SAN)
line(DX0 + 12, y + 226, DX1 - 12, y + 226, RULE, 1)
text(DX0 + 12, y + 234, "入驻", 9.5, INK2, SAN)
para(DX0 + 12, y + 250, "机械与汽车工程学院、人工智能学院、电气工程学院（集成电路学院）二至四年级本科 5000 余人及部分研究生。",
     9, INK, SAN, 1.6, 204)
line(DX0 + 12, y + 364, DX1 - 12, y + 364, RULE, 1)
text(DX0 + 12, y + 372, "2020 年启用", 9, RED, SAN)
text(DX0 + 12, y + 390, "省首批卓越工程师学院试点", 8.5, CLAY, SAN)
text(DX0 + 12, y + 406, "与校本部图书馆通借通还", 8.5, CLAY, SAN)

LX0, LX1 = DX1 + 14, RIGHT
box(LX0, y + 14, LX1, y + 444, CARD, RULE, 1)
text(LX0 + 12, y + 24, "两套空间逻辑", 11, RED, SER, "SemiBold")
text(LX0 + 12, y + 46, "校本部｜历史存量", 9.5, INK, SAN)
para(LX0 + 12, y + 62, "自西向东：湖景—教学—宿舍，走廊式串联；扩建靠填空，靠场景识路。",
     9.5, INK2, SAN, 1.65, 186)
text(LX0 + 12, y + 132, "新校区｜增量未来", 9.5, INK, SAN)
para(LX0 + 12, y + 148, "四分区方格骨架，宿舍、教学、科研、孵化各归其位。",
     9.5, INK2, SAN, 1.65, 186)
line(LX0 + 12, y + 208, LX1 - 12, y + 208, RULE, 1)
text(LX0 + 12, y + 216, "面积口径未定", 9, CLAY, SAN)
para(LX0 + 12, y + 232, "校本部有 1400 余亩、1136 亩两种说法，全校合计 1700 余亩；本页只写全校口径。",
     8.5, INK2, SAN, 1.6, 186)
line(LX0 + 12, y + 310, LX1 - 12, y + 310, RULE, 1)
text(LX0 + 12, y + 318, "两区之间的连接", 9, CLAY, SAN)
para(LX0 + 12, y + 334, "两馆通借通还；新校区图文信息中心 1.15 万㎡。",
     8.5, INK2, SAN, 1.6, 186)
line(LX0 + 12, y + 356, LX1 - 12, y + 356, RULE, 1)
text(LX0 + 12, y + 364, "85 年的时间差", 9, CLAY, SAN)
para(LX0 + 12, y + 380, "1935 年办学在本部；2020 年新校区启用，中间隔了 85 年——两套空间逻辑是这个时间差的结果。",
     8.5, INK2, SAN, 1.55, 186)

# ================= ④ 人群 =================
y, h = 1024, 186
text(M, y - 2, "④  人不是一个总数，是四类日常", 13, RED, SAN, None, track=1)
text(M, y + 16, "一图标 ≈ 2000 人（示意刻度，非精确）；占比以百分比文字给出，不画环形图", 9.5, INK2, SAN)
GROUPS = [("本科 22000 余人", 11, "课堂实验 · 自主学习 · 社团运动 · 食宿交往", "60 余个专业 · 国家级一流专业点 19 个"),
          ("研究生 3100 余人", 2, "科研实验 · 导师交流 · 学术实训", "18 个一级学科硕士点 · 15 个专业学位类别"),
          ("教职工 1800 余人", 1, "教学科研 · 办公配套 · 通勤生活", "高级职称 600 余人 · 省级以上人才 190 余人次"),
          ("校友与访客", 0, "合作交流 · 来访参观（官网未公布人数）", "全国毕业生就业典型经验 50 强高校")]
for i, (nm, cnt, need, extra) in enumerate(GROUPS):
    ry = y + 40 + i * 36
    text(M, ry, nm, 11.5, INK, SAN)
    if cnt == 0:
        text(M + 128, ry - 1, "无公开计数", 9, CLAY, SAN)
    else:
        for k in range(11):
            col = RED if k < cnt else SAND
            d.rectangle([u(M + 128 + k * 15), u(ry + 2), u(M + 139 + k * 15), u(ry + 12)], fill=col)
    text(M + 128, ry + 15, need, 8.5, INK2, SAN)

cx0 = M + 372
cw4 = (W - 2 * M - 372 - 14) / 2.0
for i, (nm, cnt, need, extra) in enumerate(GROUPS):
    cx = cx0 + (i % 2) * (cw4 + 14)
    cy = y + 14 + (i // 2) * 82
    box(cx, cy, cx + cw4, cy + 74, CARD, RULE, 1)
    d.rectangle([u(cx), u(cy), u(cx + 3), u(cy + 74)], fill=RED)
    text(cx + 12, cy + 8, nm.split(" ")[0], 11.5, INK, SAN)
    text(cx + 12, cy + 26, need, 9, INK2, SAN)
    text(cx + 12, cy + 46, extra, 9, RED, SAN)

# ================= ⑤ 建筑与设施 =================
y, h = 1222, 112
text(M, y - 2, "⑤  建筑与设施：五条硬件线", 13, RED, SAN, None, track=1)
text(RIGHT, y + 1, "仅作标识，不作体量对比", 10, CLAY, SAN, anchor="ra")
FIVE = [("教学", "19 个教学机构", "60 余个本科专业 · 11 个通过工程教育认证"),
        ("科研", "43 个省级以上平台", "含国家地方联合工程研究中心 1 个"),
        ("图情", "172.7 万册", "纸质图书 · 电子图书 117.6 万册 · 阅览座位 5200 余"),
        ("文体", "田径场 · 综合馆", "体育场馆与校园景区共用日常动线"),
        ("生活", "校舍 80.01 万㎡", "仪器设备 9.52 亿元 · 两校区图书馆通借通还")]
cw5 = (W - 2 * M - 4 * 10) / 5.0
for i, (t1, t2, t3) in enumerate(FIVE):
    x0 = M + i * (cw5 + 10)
    box(x0, y + 14, x0 + cw5, y + h - 16, CARD, RULE, 1)
    text(x0 + 11, y + 22, t1, 11.5, RED, SER, "SemiBold")
    text(x0 + 11, y + 42, t2, 13.5, INK, SANSB)
    para(x0 + 11, y + 64, t3, 8.5, INK2, SAN, 1.55, cw5 - 22)

# ================= ⑥ 现状六景 =================
y, h = 1346, 112
text(M, y - 2, "⑥  校本部六景（同一图纸的六处细部）", 13, RED, SAN, None, track=1)
text(RIGHT, y - 2, "与 ③ 左图同一张平面图，放大看六类功能组团；不放照片", 10, CLAY, SAN, anchor="ra")
SIX = [(0.065, 0.471, 0.245, 0.539, "① 湖景与水系"),
       (0.220, 0.326, 0.400, 0.394, "② 北部教学组团"),
       (0.300, 0.466, 0.480, 0.534, "③ 田径运动场"),
       (0.070, 0.686, 0.250, 0.754, "④ 学生宿舍组团"),
       (0.280, 0.626, 0.460, 0.694, "⑤ 中心广场组团"),
       (0.440, 0.696, 0.620, 0.764, "⑥ 东南弧形组团")]
cw6 = (W - 2 * M - 5 * 11) / 6.0
for i, (fx0, fy0, fx1, fy1, lab) in enumerate(SIX):
    x0 = M + i * (cw6 + 11)
    paste_contain(pc(fx0, fy0, fx1, fy1), x0, y + 12, x0 + cw6, y + 74, bg=PAPER)
    box(x0, y + 12, x0 + cw6, y + 74, None, (255, 255, 255), 2)
    text(x0, y + 82, lab, 10.5, INK, SAN)

# ================= ⑦ 学科与平台 =================
y, h = 1470, 180
text(M, y - 2, "⑦  学科与平台：三组基线不跨组比长短，学科水平单列文字", 13, RED, SAN, None, track=1)
GRP = [("学科点（个）", [("一级学科硕士点", 18), ("专业学位类别", 15), ("交叉学科硕士点", 9)]),
       ("专业与平台（个）", [("国家级一流专业点", 19), ("省级一流专业点", 29), ("省级以上平台", 43)]),
       ("课程（门 / 门次）", [("国家级一流课程", 12), ("省级一流课程", 100)])]
gw = (W - 2 * M - 3 * 14) / 4.0
for gi, (gname, rows) in enumerate(GRP):
    gx = M + gi * (gw + 14)
    box(gx, y + 14, gx + gw, y + h - 24, CARD, RULE, 1)
    text(gx + 11, y + 22, gname, 10.5, RED, SAN)
    text(gx + gw - 11, y + 22, "0 – 本组最大值", 8.5, CLAY, SAN, anchor="ra")
    mx = max(v for _, v in rows)
    if len(rows) == 2:
        para(gx + 11, y + 124, "门次含重复计数，不与门数直接相加；此处只表示量级。",
             8.5, CLAY, SAN, 1.55, gw - 22)
    for i, (nm, v) in enumerate(rows):
        by = y + 46 + i * 30
        text(gx + 11, by, nm, 9, INK2, SAN)
        text(gx + gw - 11, by, str(v), 10.5, INK, SANSB, anchor="ra")
        d.rectangle([u(gx + 11), u(by + 15), u(gx + gw - 11), u(by + 22)], fill=SAND)
        d.rectangle([u(gx + 11), u(by + 15), u(gx + 11 + (gw - 54) * (v / float(mx))), u(by + 22)], fill=RED)
# 第四组：学科水平（纯文字）
gx = M + 3 * (gw + 14)
box(gx, y + 14, gx + gw, y + h - 24, CARD, RULE, 1)
text(gx + 11, y + 22, "学科水平（非计数）", 10.5, RED, SAN)
TXT4 = [("第五轮学科评估", "1 个 B+ · 3 个 C 档"),
        ("ESI 全球前 1%", "工程学 · 化学 · 材料科学"),
        ("省高峰学科", "生物工程（一类）"),
        ("", "系统科学 · 纺织科学与工程（三类）")]
yy = y + 42
for k, v in TXT4:
    if k:
        text(gx + 11, yy, k, 8.5, CLAY, SAN)
        yy += 12
    text(gx + 11, yy, v, 9.5, INK, SAN)
    yy += 20
text(M, y + h - 18, "组内归一才能比长短：学科点、平台与专业点、课程三类量纲不同，跨组比较会得出错误结论。",
     9.5, CLAY, SAN)

# ================= ⑧ 现状思考 =================
y, h = 1662, 96
text(M, y - 2, "⑧  现状思考", 13, RED, SAN, None, track=1)
text(M, y + 16, "· 两校区并置带来通勤与协同成本，“一校两区”的空间账尚未算清", 11, INK, SAN)
text(M, y + 34, "· 43 个平台、19 个国家级专业点与 1 个 B+ 学科之间，耦合度并不均衡", 11, INK, SAN)
text(M, y + 52, "· 尚无博士学位授予权（省立项重点建设），研究生规模受学科层级限制", 11, INK, SAN)
text(M, y + 70, "· 老区混合、新区分区，两套空间逻辑需要一套叙事同时说清", 11, INK, SAN)
box(RIGHT - 206, y + 4, RIGHT, y + h - 2, None, RED, 1.4, 2)
text((RIGHT - 206 + RIGHT) / 2, y + 14, "作者判断", 10.5, RED, SER, "SemiBold", anchor="ma")
for i, s in enumerate(("两区不是并列，是先后", "老区靠填空，新区先规划", "两套空间逻辑，一套叙事")):
    text(RIGHT - 196, y + 34 + i * 14, "· " + s, 9, INK, SAN)

# ================= 底注 =================
line(M, 1772, RIGHT, 1772, RULE, 1)
text(M, 1778, "数据来源：学校官网《学校简介》（截至 2026 年 8 月底）、校史沿革页、图书馆本馆简介、国际工程师学院官网、中国政府采购网招标公告。",
     9, INK2, SAN)
text(M, 1789, "口径说明：本页为课程作业的分析归纳，不含招生计划、就业与经费数据；占比与合计均为约数，四舍五入至整数；无官方出处的距离类数值不上版。",
     9, INK2, SAN)
text(M, 1804, "图例：①–⑥ 为校区六处组团，编号与 ③ 区平面图锚点一一对应；条形长度仅组内可比、不跨组比较。逐条核对见 02-数据集与逻辑定稿/基础数据集.csv（64 条：已核对 56 · 须改 4 · 待核 3 · 待补 1）。",
     9, INK2, SAN)

for _sy in (230, 346, 558, 1022, 1220, 1344, 1468, 1660):
    section_mark(_sy)

img = img.resize((W, H), Image.LANCZOS)
img.save(OUT, "PNG")
print("saved", OUT, os.path.getsize(OUT))




