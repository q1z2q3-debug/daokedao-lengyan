# -*- coding: utf-8 -*-
"""第二批补缺图（2/20/22/25/30 节）：Python 算几何，吐手写 SVG。中文由 SVG text 输出。"""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "fig"
INK = "#25211D"; INK2 = "#3B352F"; OCHRE = "#994433"
BROWN = "#7C6D5C"; LINE = "#DCD5C8"; PAPER2 = "#FCFAF6"; GREEN = "#5A7050"
SERIF = "'Noto Serif SC','Songti SC','Source Han Serif SC',serif"

def head(W, H, title, sub):
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
         f'font-family="{SERIF}" font-size="15" fill="{INK}">',
         f'<rect width="{W}" height="{H}" fill="{PAPER2}"/>',
         f'<text x="380" y="50" text-anchor="middle" font-size="24" letter-spacing="6" fill="{INK}">{title}</text>',
         f'<text x="380" y="76" text-anchor="middle" font-size="13" letter-spacing="2" fill="{BROWN}">{sub}</text>']
    return p

def tail(p, note):
    p.append(f'<text x="380" y="{p[-1].split("y=\"")[1].split("\"")[0] if False else 528}" text-anchor="middle" font-size="13" fill="{BROWN}">{note}</text>')
    p.append('</svg>')
    return "\n".join(p)

# ---------- 图：第2节 淫难缘起链条 ----------
def fig_yinnan():
    W, H = 760, 440
    p = head(W, H, "淫席之难 · 启请最初方便", "多闻未至道力，习气现行被转；咒护戒体，正宗分由最初方便开出")
    nodes = [
        ("①", "独游乞食", "无侣无护，等慈无遮", INK2),
        ("②", "淫席咒摄", "摩登伽女梵咒，将毁戒体", OCHRE),
        ("③", "顶光宣咒", "佛顶放光，化佛说咒", INK2),
        ("④", "文殊救护", "持咒往护，恶咒消灭", GREEN),
        ("⑤", "启请方便", "悲泣请奢摩他三摩禅那", OCHRE),
    ]
    bw, bh, y0, gap = 126, 132, 132, 14
    x0 = (W - (5 * bw + 4 * gap)) / 2
    for i, (num, t, d, col) in enumerate(nodes):
        x = x0 + i * (bw + gap)
        p.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="{bh}" rx="10" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        p.append(f'<circle cx="{x+bw/2}" cy="{y0+30}" r="17" fill="#FBF3EE" stroke="{col}" stroke-width="1.6"/>')
        p.append(f'<text x="{x+bw/2}" y="{y0+36}" text-anchor="middle" font-size="15" fill="{col}">{num}</text>')
        p.append(f'<text x="{x+bw/2}" y="{y0+72}" text-anchor="middle" font-size="16" fill="{INK}">{t}</text>')
        # 小字两行
        parts = d.split("，")
        for j, seg in enumerate(parts):
            p.append(f'<text x="{x+bw/2}" y="{y0+96+j*19}" text-anchor="middle" font-size="12.5" fill="{BROWN}">{seg}</text>')
        if i < 4:
            ax = x + bw + gap/2
            p.append(f'<text x="{ax}" y="{y0+bh/2+5}" text-anchor="middle" font-size="18" fill="{BROWN}">›</text>')
    p.append(f'<text x="380" y="320" text-anchor="middle" font-size="14" fill="{INK2}">阿难多闻第一，却伏不住现行习气——此难是每个修行人的镜子</text>')
    p.append(f'<text x="380" y="360" text-anchor="middle" font-size="13" fill="{BROWN}">所请不是再闻义理，而是止定入手的实修门路：奢摩他 · 三摩 · 禅那</text>')
    p.append('</svg>')
    return "\n".join(p)

# ---------- 图：第20节 破四大和合 ----------
def fig_sidahe():
    import math
    W, H = 760, 576
    p = head(W, H, "破四大和合 · 性色真空", "地水火风寄缘现前，各无实来处；破实有和合，非废缘起")
    cx, cy, R = 380, 300, 158
    items = [("地", "坚", "邻虚尘析归空"), ("水", "湿", "方诸承水寄缘"),
             ("火", "暖", "阳燧取火无我"), ("风", "动", "风性无相所来")]
    for i, (name, xing, note) in enumerate(items):
        a = math.radians(-90 + i * 360 / 4)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        p.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{LINE}" stroke-width="1.5"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="88" fill="#FBF3EE" stroke="{OCHRE}" stroke-width="2"/>')
    p.append(f'<text x="{cx}" y="{cy-12}" text-anchor="middle" font-size="18" fill="{OCHRE}">性色真空</text>')
    p.append(f'<text x="{cx}" y="{cy+16}" text-anchor="middle" font-size="15" fill="{INK2}">性空真色 · 色空不二</text>')
    for i, (name, xing, note) in enumerate(items):
        a = math.radians(-90 + i * 360 / 4)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="54" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        p.append(f'<text x="{x:.1f}" y="{y-4:.1f}" text-anchor="middle" font-size="18" fill="{INK}">{name}　{xing}</text>')
        p.append(f'<text x="{x:.1f}" y="{y+20:.1f}" text-anchor="middle" font-size="12.5" fill="{BROWN}">{note}</text>')
    p.append(f'<text x="380" y="548" text-anchor="middle" font-size="13" fill="{BROWN}">四大缘起宛然、性空而真；佛拨的是「四大实有和合实体」之执，非拨无四大</text>')
    p.append('</svg>')
    return "\n".join(p)

# ---------- 图：第22节 心遍十方·身如浮沤 ----------
def fig_xinbian():
    W, H = 760, 470
    p = head(W, H, "心遍十方 · 身如浮沤", "心精遍圆含裹十方是性遍；父母身如微尘浮沤是起灭无从")
    # 左框 心遍
    p.append(f'<rect x="60" y="118" width="300" height="220" rx="12" fill="#FBF3EE" stroke="{OCHRE}" stroke-width="2"/>')
    p.append(f'<circle cx="210" cy="200" r="58" fill="#fff" stroke="{OCHRE}" stroke-width="1.8"/>')
    p.append(f'<text x="210" y="196" text-anchor="middle" font-size="18" fill="{OCHRE}">心精遍圆</text>')
    p.append(f'<text x="210" y="220" text-anchor="middle" font-size="15" fill="{INK2}">含裹十方</text>')
    p.append(f'<text x="210" y="292" text-anchor="middle" font-size="13" fill="{BROWN}">离执则尘刹皆在妙明心中</text>')
    p.append(f'<text x="210" y="314" text-anchor="middle" font-size="12.5" fill="{BROWN}">是性遍法界，非身量想象扩大</text>')
    # 右框 身如浮沤
    p.append(f'<rect x="400" y="118" width="300" height="220" rx="12" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
    p.append(f'<circle cx="550" cy="200" r="34" fill="#fff" stroke="{BROWN}" stroke-width="1.6"/>')
    p.append(f'<text x="550" y="206" text-anchor="middle" font-size="16" fill="{INK2}">浮沤</text>')
    p.append(f'<text x="550" y="262" text-anchor="middle" font-size="16" fill="{INK}">父母所生身</text>')
    p.append(f'<text x="550" y="292" text-anchor="middle" font-size="13" fill="{BROWN}">犹虚空吹一微尘，若存若亡</text>')
    p.append(f'<text x="550" y="314" text-anchor="middle" font-size="12.5" fill="{BROWN}">起灭无从，非薄弃色身</text>')
    # 底横条 愿心坚固
    p.append(f'<rect x="60" y="372" width="640" height="62" rx="10" fill="#FBF3EE" stroke="{OCHRE}" stroke-width="1.6"/>')
    p.append(f'<text x="380" y="400" text-anchor="middle" font-size="17" fill="{OCHRE}">舜若多性可消亡，烁迦啰心无动转</text>')
    p.append(f'<text x="380" y="422" text-anchor="middle" font-size="12.5" fill="{BROWN}">偈是悟后发愿，愿与悟相续，非泛颂</text>')
    p.append('</svg>')
    return "\n".join(p)

# ---------- 图：第25节 迷无因喻组 ----------
def fig_miwuyin():
    W, H = 760, 520
    p = head(W, H, "迷无因 · 七大圆融", "迷本无根，悟不生迷；一性应现，圆融无碍")
    cards = [
        ("迷人聚落", "惑南为北，本头不失；歇狂即归，非从外得"),
        ("翳人空花", "翳除花灭，空本不生花；迷毕竟空"),
        ("金矿木灰", "金一纯不更杂，灰成不重为木；悟后不迷"),
        ("水中日影", "两人各随日影，一性应现；小大不相碍"),
    ]
    cw, ch, x0, y0, gx, gy = 310, 148, 70, 116, 20, 20
    for i, (t, d) in enumerate(cards):
        r, c = divmod(i, 2)
        x = x0 + c * (cw + gx); y = y0 + r * (ch + gy)
        p.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="10" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        p.append(f'<text x="{x+24}" y="{y+44}" font-size="17" fill="{OCHRE}">{t}</text>')
        for j, seg in enumerate(d.split("；")):
            p.append(f'<text x="{x+24}" y="{y+82+j*24}" font-size="13.5" fill="{INK2}">{seg}</text>')
    p.append(f'<text x="380" y="476" text-anchor="middle" font-size="13" fill="{BROWN}">迷不因迷有、不因悟出；觉迷迷灭，觉不生迷。求迷因本身是迷，歇即悟</text>')
    p.append('</svg>')
    return "\n".join(p)

# ---------- 图：第30节 六尘门圆通 ----------
def fig_liuchenmen():
    W, H = 760, 500
    p = head(W, H, "六尘门圆通 · 各随所契", "迷时尘为碍，悟时尘即圆通门；门无胜劣，人有所契")
    cards = [
        ("声", "憍陈那", "观音声悟四谛，妙音密圆"),
        ("色", "优波尼沙陀", "不净白骨归空，空色二无"),
        ("香", "香严童子", "香气非木空烟火，去来无著"),
        ("味", "药王药上", "尝草木金石，遍知味性"),
        ("触", "紫金光比丘尼等", "触尘门入圆通"),
        ("法", "法尘门诸圣", "法尘门同陈所契"),
    ]
    cw, ch, x0, y0, gx, gy = 220, 138, 50, 116, 15, 18
    for i, (men, sheng, d) in enumerate(cards):
        r, c = divmod(i, 3)
        x = x0 + c * (cw + gx); y = y0 + r * (ch + gy)
        p.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="10" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        p.append(f'<text x="{x+22}" y="{y+40}" font-size="18" fill="{OCHRE}">{men}尘</text>')
        p.append(f'<text x="{x+22}" y="{y+72}" font-size="15" fill="{INK}">{sheng}</text>')
        p.append(f'<text x="{x+22}" y="{y+102}" font-size="12.5" fill="{BROWN}">{d}</text>')
    p.append(f'<text x="380" y="462" text-anchor="middle" font-size="13" fill="{BROWN}">二十五门各各圆通，非一门独胜；卷六文殊拣选耳根，是就此方机宜，非否定余门</text>')
    p.append('</svg>')
    return "\n".join(p)

for key, fn in [("yinnan", fig_yinnan), ("sidahe", fig_sidahe), ("xinbian", fig_xinbian),
                 ("miwuyin", fig_miwuyin), ("liuchenmen", fig_liuchenmen)]:
    (OUT / f"{key}.svg").write_text(fn(), encoding="utf-8")
print("ok", key)
