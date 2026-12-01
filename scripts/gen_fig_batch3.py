# -*- coding: utf-8 -*-
"""第三批补缺图（37/38/39/42/55 节）：Python 算几何，吐手写 SVG。中文由 SVG text 输出。"""
import math, pathlib

OUT = pathlib.Path(__file__).resolve().parent / "fig"
INK = "#25211D"; INK2 = "#3B352F"; OCHRE = "#994433"
BROWN = "#7C6D5C"; LINE = "#DCD5C8"; PAPER2 = "#FCFAF6"; GREEN = "#5A7050"
SERIF = "'Noto Serif SC','Songti SC','Source Han Serif SC',serif"

def head(W, H, title, sub):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'font-family="{SERIF}" font-size="15" fill="{INK}">',
            f'<rect width="{W}" height="{H}" fill="{PAPER2}"/>',
            f'<text x="380" y="50" text-anchor="middle" font-size="24" letter-spacing="6" fill="{INK}">{title}</text>',
            f'<text x="380" y="76" text-anchor="middle" font-size="13" letter-spacing="2" fill="{BROWN}">{sub}</text>']

# ---------- 图：第37节 持戒诵咒·建立道场 ----------
def fig_daochang():
    W, H = 760, 430
    p = head(W, H, "持戒诵咒 · 建立道场", "戒为基、咒为助、愿为导；坛相是助缘，戒净愿真为本")
    cards = [
        ("戒 · 四种律仪", ["身三口四不失遗", "心三口四，不缘色香味触", "心尚不缘，魔事不生"]),
        ("咒 · 诵咒结界", ["诵咒一百八遍而后结界", "方圆丈六八角坛", "坛心莲花安钵盛露水"]),
        ("愿 · 发愿安居", ["初七日顶礼 · 二七发愿", "三七持咒，第七日摩顶", "三七后端坐安居百日"]),
    ]
    cw, ch, x0, y0, gap = 196, 178, 70, 120, 22
    for i, (t, lines) in enumerate(cards):
        x = x0 + i * (cw + gap)
        p.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="{ch}" rx="10" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        p.append(f'<text x="{x+cw/2}" y="{y0+40}" text-anchor="middle" font-size="17" fill="{OCHRE}">{t}</text>')
        for j, ln in enumerate(lines):
            p.append(f'<text x="{x+cw/2}" y="{y0+82+j*30}" text-anchor="middle" font-size="13" fill="{INK2}">{ln}</text>')
        if i < 2:
            ax = x + cw + gap/2
            p.append(f'<text x="{ax}" y="{y0+ch/2+5}" text-anchor="middle" font-size="18" fill="{BROWN}">›</text>')
    p.append(f'<text x="380" y="352" text-anchor="middle" font-size="14" fill="{INK2}">法要在持戒、发愿、持咒与身心明净；坛越华丽非所以为功</text>')
    p.append(f'<text x="380" y="386" text-anchor="middle" font-size="13" fill="{BROWN}">咒力冥资是助缘，仍须持戒发愿、自心开悟，不替人修行</text>')
    p.append('</svg>')
    return "\n".join(p)

# ---------- 图：第38节 佛顶神咒·咒心 ----------
def fig_zhuxin():
    W, H = 760, 520
    p = head(W, H, "佛顶神咒 · 咒心总持", "陀罗尼一字含无量义；不翻字义，咒为助缘")
    cx, cy, R = 380, 300, 168
    items = ["出生诸佛", "降魔制外", "五逆无间 · 如风散沙"]
    for i, name in enumerate(items):
        a = math.radians(-90 + i * 360 / 3)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        p.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{LINE}" stroke-width="1.5"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="90" fill="#FBF3EE" stroke="{OCHRE}" stroke-width="2"/>')
    p.append(f'<text x="{cx}" y="{cy-14}" text-anchor="middle" font-size="18" fill="{OCHRE}">咒心 · 陀罗尼</text>')
    p.append(f'<text x="{cx}" y="{cy+14}" text-anchor="middle" font-size="14.5" fill="{INK2}">总持 · 一字含无量义</text>')
    for i, name in enumerate(items):
        a = math.radians(-90 + i * 360 / 3)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="56" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        p.append(f'<text x="{x:.1f}" y="{y+5:.1f}" text-anchor="middle" font-size="14.5" fill="{INK2}">{name}</text>')
    p.append(f'<text x="380" y="470" text-anchor="middle" font-size="13" fill="{BROWN}">总持梵音存目，不逐音节强译；持咒前提是发心求菩提，非把护身当保护伞</text>')
    p.append('</svg>')
    return "\n".join(p)

# ---------- 图：第39节 乾慧地·修行渐次 ----------
def fig_qianhui():
    W, H = 760, 430
    p = head(W, H, "乾慧地 · 修行渐次", "观慧初起为渐次第一步；位次施设，非爬阶梯")
    cards = [
        ("乾慧地", ["乾喻未润，观慧初炽", "未得理水润泽", "有观慧而未证真，未入流位"]),
        ("二转依号", ["转烦恼依大涅槃", "转生死依无上菩提", "妙性本具，迷时众生悟时菩提"]),
        ("识二颠倒因", ["众生颠倒 · 世界颠倒", "识此因则颠倒不生", "颠倒不生，方是真三摩地"]),
    ]
    cw, ch, x0, y0, gap = 196, 178, 70, 120, 22
    for i, (t, lines) in enumerate(cards):
        x = x0 + i * (cw + gap)
        p.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="{ch}" rx="10" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        p.append(f'<text x="{x+cw/2}" y="{y0+40}" text-anchor="middle" font-size="17" fill="{OCHRE}">{t}</text>')
        for j, ln in enumerate(lines):
            p.append(f'<text x="{x+cw/2}" y="{y0+82+j*30}" text-anchor="middle" font-size="13" fill="{INK2}">{ln}</text>')
    p.append(f'<text x="380" y="352" text-anchor="middle" font-size="14" fill="{INK2}">四十四心、五十五位是观行功德的施设假名，非一级级晋级</text>')
    p.append(f'<text x="380" y="386" text-anchor="middle" font-size="13" fill="{BROWN}">二转依是转迷，非修成后新得的菩提涅槃</text>')
    p.append('</svg>')
    return "\n".join(p)

# ---------- 图：第42节 十信·十住 ----------
def fig_shixin():
    W, H = 760, 540
    p = head(W, H, "十信 · 十住", "乾慧心中真妙流入，中中流入，如莲开敷")
    xin = ["信心住", "念心住", "精进心", "慧心住", "定心住", "不退心", "护法心", "回向心", "戒心住", "愿心住"]
    zhu = ["发心住", "治地住", "修行住", "生贵住", "方便具足住", "正心住", "不退住", "童真住", "法王子住", "灌顶住"]
    # 左列 十信
    p.append(f'<rect x="80" y="116" width="290" height="330" rx="10" fill="#FBF3EE" stroke="{OCHRE}" stroke-width="1.8"/>')
    p.append(f'<text x="225" y="150" text-anchor="middle" font-size="18" fill="{OCHRE}">十信（十心住）</text>')
    for i, s in enumerate(xin):
        y = 188 + i * 25
        p.append(f'<text x="110" y="{y}" font-size="14" fill="{INK2}">{i+1}. {s}</text>')
    # 右列 十住
    p.append(f'<rect x="390" y="116" width="290" height="330" rx="10" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
    p.append(f'<text x="535" y="150" text-anchor="middle" font-size="18" fill="{OCHRE}">十住</text>')
    for i, s in enumerate(zhu):
        y = 188 + i * 25
        p.append(f'<text x="420" y="{y}" font-size="14" fill="{INK2}">{i+1}. {s}</text>')
    p.append(f'<text x="380" y="486" text-anchor="middle" font-size="13" fill="{BROWN}">十心涉入圆成一心后安住圣位；同一精明深进，非官职升等，灌顶犹非究竟</text>')
    p.append('</svg>')
    return "\n".join(p)

# ---------- 图：第55节 诸根互用·归无所得 ----------
def fig_hugong():
    W, H = 760, 548
    p = head(W, H, "诸根互用 · 归无所得", "识阴尽，六门合开，一根具根之用；本自具足，无少法可得")
    cx, cy, R = 380, 286, 142
    roots = ["眼根", "耳根", "鼻根", "舌根", "身根", "意根"]
    for i, name in enumerate(roots):
        a = math.radians(-90 + i * 360 / 6)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        p.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{LINE}" stroke-width="1.5"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="88" fill="#FBF3EE" stroke="{OCHRE}" stroke-width="2"/>')
    p.append(f'<text x="{cx}" y="{cy-14}" text-anchor="middle" font-size="18" fill="{OCHRE}">识阴尽</text>')
    p.append(f'<text x="{cx}" y="{cy+14}" text-anchor="middle" font-size="15" fill="{INK2}">诸根互用 · 见闻通邻</text>')
    for i, name in enumerate(roots):
        a = math.radians(-90 + i * 360 / 6)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="40" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        p.append(f'<text x="{x:.1f}" y="{y+5:.1f}" text-anchor="middle" font-size="15" fill="{INK2}">{name}</text>')
    p.append(f'<text x="380" y="474" text-anchor="middle" font-size="14" fill="{INK2}">如净琉璃内含宝月，从互用中超诸位；是自然境界，非追求的神通</text>')
    p.append(f'<text x="380" y="506" text-anchor="middle" font-size="13" fill="{BROWN}">圆满菩提本自具足，修唯除妄，非从外得；得个什么反是妄</text>')
    p.append('</svg>')
    return "\n".join(p)

for key, fn in [("daochang", fig_daochang), ("zhuxin", fig_zhuxin), ("qianhui", fig_qianhui),
                 ("shixin", fig_shixin), ("hugong", fig_hugong)]:
    (OUT / f"{key}.svg").write_text(fn(), encoding="utf-8")
print("ok")
