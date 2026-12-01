# -*- coding: utf-8 -*-
"""卷一义理双图：Python 算几何，吐手写 SVG。中文由 SVG text 输出，不交生图模型。
产出 scripts/fig/qixin.svg、scripts/fig/budong.svg。"""
import math, pathlib

OUT = pathlib.Path(__file__).resolve().parent / "fig"
INK = "#25211D"; INK2 = "#3B352F"; OCHRE = "#994433"
BROWN = "#7C6D5C"; LINE = "#DCD5C8"; PAPER2 = "#FCFAF6"
SERIF = "'Noto Serif SC','Songti SC','Source Han Serif SC',serif"

# ---------- 图一：七处征心 ----------
def fig_qixin():
    W, H = 760, 560
    cx, cy, R = 380, 300, 178
    nodes = ["① 身内", "② 身外", "③ 潜根里", "④ 闭眼见内",
             "⑤ 随所合处", "⑥ 当在中间", "⑦ 一切无著"]
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                 f'font-family="{SERIF}" font-size="15" fill="{INK}">')
    parts.append(f'<rect width="{W}" height="{H}" fill="{PAPER2}"/>')
    # 标题
    parts.append(f'<text x="380" y="52" text-anchor="middle" font-size="24" letter-spacing="6" '
                 f'fill="{INK}">七处征心 · 七番皆破</text>')
    parts.append(f'<text x="380" y="78" text-anchor="middle" font-size="13" letter-spacing="2" '
                 f'fill="{BROWN}">阿难七番退守，佛一一勘破：心无定处，妄执无处可安</text>')
    # 中心到节点连线
    for i in range(7):
        a = math.radians(-90 + i * 360 / 7)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" '
                     f'stroke="{LINE}" stroke-width="1.5"/>')
    # 中心圆
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="86" fill="#FBF3EE" stroke="{OCHRE}" stroke-width="2"/>')
    parts.append(f'<text x="{cx}" y="{cy-12}" text-anchor="middle" font-size="18" fill="{OCHRE}">推求识心</text>')
    parts.append(f'<text x="{cx}" y="{cy+16}" text-anchor="middle" font-size="16" fill="{INK2}">了不可得</text>')
    # 节点
    for i, name in enumerate(nodes):
        a = math.radians(-90 + i * 360 / 7)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="46" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x:.1f}" y="{y+5:.1f}" text-anchor="middle" font-size="14.5" fill="{INK2}">{name}</text>')
        # 赭叉（被破）：画在节点圆内右上角，避开标题与连线
        ox, oy = x + 27, y - 27
        s = 9
        parts.append(f'<g stroke="{OCHRE}" stroke-width="2.4" stroke-linecap="round">'
                     f'<line x1="{ox-s:.1f}" y1="{oy-s:.1f}" x2="{ox+s:.1f}" y2="{oy+s:.1f}"/>'
                     f'<line x1="{ox+s:.1f}" y1="{oy-s:.1f}" x2="{ox-s:.1f}" y2="{oy+s:.1f}"/></g>')
    # 底部注
    parts.append(f'<text x="380" y="528" text-anchor="middle" font-size="13" fill="{BROWN}">'
                 f'破的是「心有固定方所、实自体性」之执，不是破见闻觉知之用</text>')
    parts.append('</svg>')
    return "\n".join(parts)

# ---------- 图二：见性不动 ----------
def fig_budong():
    W, H = 760, 480
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                 f'font-family="{SERIF}" font-size="15" fill="{INK}">')
    parts.append(f'<rect width="{W}" height="{H}" fill="{PAPER2}"/>')
    parts.append(f'<text x="380" y="52" text-anchor="middle" font-size="24" letter-spacing="6" fill="{INK}">见性不动</text>')
    parts.append(f'<text x="380" y="78" text-anchor="middle" font-size="13" letter-spacing="2" fill="{BROWN}">境有开合摇动，见性无舒卷、无摇动</text>')
    # 上：动相区
    parts.append(f'<rect x="70" y="110" width="620" height="150" rx="10" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
    parts.append(f'<text x="100" y="142" font-size="15" fill="{BROWN}">境 · 根（动）</text>')
    # 左：佛手开合（双向张弛箭头，左端朝左、右端朝右）
    parts.append('<g stroke="%s" stroke-width="2.2" stroke-linecap="round" fill="none">' % BROWN)
    parts.append('<line x1="238" y1="190" x2="352" y2="190"/>')
    parts.append('<line x1="238" y1="190" x2="252" y2="182"/><line x1="238" y1="190" x2="252" y2="198"/>')
    parts.append('<line x1="352" y1="190" x2="338" y2="182"/><line x1="352" y1="190" x2="338" y2="198"/>')
    parts.append('</g>')
    parts.append(f'<text x="295" y="236" text-anchor="middle" font-size="15" fill="{INK2}">佛手开合　〈手有开有合〉</text>')
    # 右：头摇动（圆 + 左右水平箭头）
    parts.append('<g stroke="%s" stroke-width="2.2" stroke-linecap="round" fill="none">' % BROWN)
    parts.append('<circle cx="560" cy="190" r="26" fill="none"/>')
    parts.append('<line x1="534" y1="190" x2="506" y2="190"/><line x1="506" y1="190" x2="518" y2="184"/><line x1="506" y1="190" x2="518" y2="196"/>')
    parts.append('<line x1="586" y1="190" x2="614" y2="190"/><line x1="614" y1="190" x2="602" y2="184"/><line x1="614" y1="190" x2="602" y2="196"/>')
    parts.append('</g>')
    parts.append(f'<text x="560" y="236" text-anchor="middle" font-size="15" fill="{INK2}">阿难头摇　〈头自动摇〉</text>')
    # 分隔
    parts.append(f'<line x1="70" y1="300" x2="690" y2="300" stroke="{LINE}" stroke-dasharray="6 6"/>')
    # 下：见性不动 横贯带
    parts.append(f'<rect x="70" y="330" width="620" height="96" rx="10" fill="#FBF3EE" stroke="{OCHRE}" stroke-width="2"/>')
    parts.append(f'<text x="380" y="372" text-anchor="middle" font-size="20" fill="{OCHRE}">见性　不动</text>')
    parts.append(f'<text x="380" y="404" text-anchor="middle" font-size="14.5" fill="{INK2}">手开合而见无舒卷　·　头摇动而见无所动</text>')
    parts.append(f'<text x="380" y="462" text-anchor="middle" font-size="13" fill="{BROWN}">认动的身心境界为己，故自取流转；识取不动见性，方归寂常</text>')
    parts.append('</svg>')
    return "\n".join(parts)

# ---------- 图三：八还辨见 ----------
def fig_huan():
    W, H = 760, 580
    cx, cy, R = 380, 322, 178
    # (现相, 还归处)
    items = [("明", "还日轮"), ("暗", "还黑月"), ("通", "还户牖"), ("拥", "还墙宇"),
             ("缘", "还分别"), ("空", "还顽虚"), ("尘", "还鬱坱"), ("霁", "还清明")]
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                 f'font-family="{SERIF}" font-size="15" fill="{INK}">')
    parts.append(f'<rect width="{W}" height="{H}" fill="{PAPER2}"/>')
    parts.append(f'<text x="380" y="52" text-anchor="middle" font-size="24" letter-spacing="6" fill="{INK}">八还辨见 · 见性无还</text>')
    parts.append(f'<text x="380" y="78" text-anchor="middle" font-size="13" letter-spacing="2" fill="{BROWN}">八相各还本所因处，唯独能见之性无处可还</text>')
    for i, (xiang, huan) in enumerate(items):
        a = math.radians(-90 + i * 360 / 8)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{LINE}" stroke-width="1.5"/>')
    # 中心圆
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="86" fill="#FBF3EE" stroke="{OCHRE}" stroke-width="2"/>')
    parts.append(f'<text x="{cx}" y="{cy-12}" text-anchor="middle" font-size="18" fill="{OCHRE}">见性　无还</text>')
    parts.append(f'<text x="{cx}" y="{cy+16}" text-anchor="middle" font-size="14.5" fill="{INK2}">不汝还者非汝而谁</text>')
    # 节点
    for i, (xiang, huan) in enumerate(items):
        a = math.radians(-90 + i * 360 / 8)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="50" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x:.1f}" y="{y-6:.1f}" text-anchor="middle" font-size="16" fill="{INK}">{xiang}</text>')
        parts.append(f'<text x="{x:.1f}" y="{y+16:.1f}" text-anchor="middle" font-size="13.5" fill="{BROWN}">{huan}</text>')
    parts.append(f'<text x="380" y="548" text-anchor="middle" font-size="13" fill="{BROWN}">'
                 f'诸可还者自然非汝；能还得掉的是外缘，还不掉的是见性</text>')
    parts.append('</svg>')
    return "\n".join(parts)

# ---------- 图四：七大性真圆融 ----------
def fig_qida():
    W, H = 760, 580
    cx, cy, R = 380, 322, 178
    items = ["地", "水", "火", "风", "空", "见", "识"]
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                 f'font-family="{SERIF}" font-size="15" fill="{INK}">')
    parts.append(f'<rect width="{W}" height="{H}" fill="{PAPER2}"/>')
    parts.append(f'<text x="380" y="52" text-anchor="middle" font-size="24" letter-spacing="6" fill="{INK}">七大性真圆融 · 皆如来藏</text>')
    parts.append(f'<text x="380" y="78" text-anchor="middle" font-size="13" letter-spacing="2" fill="{BROWN}">地水火风空见识，寄缘现前，本无生灭，其性圆融</text>')
    n = len(items)
    for i, name in enumerate(items):
        a = math.radians(-90 + i * 360 / n)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{LINE}" stroke-width="1.5"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="86" fill="#FBF3EE" stroke="{OCHRE}" stroke-width="2"/>')
    parts.append(f'<text x="{cx}" y="{cy-12}" text-anchor="middle" font-size="18" fill="{OCHRE}">如来藏</text>')
    parts.append(f'<text x="{cx}" y="{cy+16}" text-anchor="middle" font-size="14.5" fill="{INK2}">性真圆融 · 本无生灭</text>')
    for i, name in enumerate(items):
        a = math.radians(-90 + i * 360 / n)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="46" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x:.1f}" y="{y+6:.1f}" text-anchor="middle" font-size="18" fill="{INK}">{name}</text>')
    parts.append(f'<text x="380" y="548" text-anchor="middle" font-size="13" fill="{BROWN}">'
                 f'七大非实有和合，寄缘现前；迷时分析为七，悟时圆融藏性</text>')
    parts.append('</svg>')
    return "\n".join(parts)

# ---------- 图五：五浊相织·澄浊还清 ----------
def fig_zhuo():
    W, H = 760, 580
    cx, cy, R = 380, 322, 178
    items = ["劫浊", "见浊", "烦恼浊", "众生浊", "命浊"]
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                 f'font-family="{SERIF}" font-size="15" fill="{INK}">')
    parts.append(f'<rect width="{W}" height="{H}" fill="{PAPER2}"/>')
    parts.append(f'<text x="380" y="52" text-anchor="middle" font-size="24" letter-spacing="6" fill="{INK}">五浊相织 · 澄浊还清</text>')
    parts.append(f'<text x="380" y="78" text-anchor="middle" font-size="13" letter-spacing="2" fill="{BROWN}">尘投净水、相织成浊；静深不动，沙土自沉，清水现前</text>')
    n = len(items)
    for i, name in enumerate(items):
        a = math.radians(-90 + i * 360 / n)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{LINE}" stroke-width="1.5"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="86" fill="#FBF3EE" stroke="{OCHRE}" stroke-width="2"/>')
    parts.append(f'<text x="{cx}" y="{cy-12}" text-anchor="middle" font-size="18" fill="{OCHRE}">因地心</text>')
    parts.append(f'<text x="{cx}" y="{cy+16}" text-anchor="middle" font-size="14.5" fill="{INK2}">不生灭 · 澄浊还清</text>')
    for i, name in enumerate(items):
        a = math.radians(-90 + i * 360 / n)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="48" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x:.1f}" y="{y+6:.1f}" text-anchor="middle" font-size="16" fill="{INK}">{name}</text>')
    parts.append(f'<text x="380" y="548" text-anchor="middle" font-size="13" fill="{BROWN}">'
                 f'五浊如尘投水、相织妄成；依不生灭圆湛性澄之，初伏客尘、永断无明</text>')
    parts.append('</svg>')
    return "\n".join(parts)

# ---------- 图六：反闻闻自性 · 旋倒闻机 ----------
def fig_erguan():
    W, H = 760, 520
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                 f'font-family="{SERIF}" font-size="15" fill="{INK}">')
    parts.append(f'<rect width="{W}" height="{H}" fill="{PAPER2}"/>')
    parts.append(f'<text x="380" y="52" text-anchor="middle" font-size="24" letter-spacing="6" fill="{INK}">反闻闻自性 · 旋倒闻机</text>')
    parts.append(f'<text x="380" y="78" text-anchor="middle" font-size="13" letter-spacing="2" fill="{BROWN}">循声逐尘是顺流，旋倒闻机返闻闻性是逆流</text>')
    # 上带：顺流 声尘 -> 耳门（灰虚线向外）
    parts.append(f'<rect x="70" y="108" width="620" height="118" rx="10" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
    parts.append(f'<text x="100" y="140" font-size="15" fill="{BROWN}">顺流 · 循声逐尘</text>')
    parts.append('<circle cx="180" cy="180" r="34" fill="#fff" stroke="%s" stroke-width="1.5"/>' % LINE)
    parts.append(f'<text x="180" y="186" text-anchor="middle" font-size="16" fill="{INK2}">声尘</text>')
    parts.append('<circle cx="580" cy="180" r="34" fill="#fff" stroke="%s" stroke-width="1.5"/>' % LINE)
    parts.append(f'<text x="580" y="186" text-anchor="middle" font-size="16" fill="{INK2}">耳门</text>')
    parts.append('<g stroke="%s" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="7 6" fill="none">' % BROWN)
    parts.append('<line x1="218" y1="180" x2="538" y2="180"/>')
    parts.append('<line x1="538" y1="180" x2="524" y2="173"/><line x1="538" y1="180" x2="524" y2="187"/>')
    parts.append('</g>')
    parts.append(f'<text x="380" y="212" text-anchor="middle" font-size="13.5" fill="{BROWN}">声来则闻、声去则随，逐尘流转</text>')
    # 下带：反闻 耳门 -> 返照闻性（赭实线回旋向内）
    parts.append(f'<rect x="70" y="256" width="620" height="118" rx="10" fill="#FBF3EE" stroke="{OCHRE}" stroke-width="2"/>')
    parts.append(f'<text x="100" y="288" font-size="15" fill="{OCHRE}">逆流 · 反闻闻性</text>')
    parts.append('<circle cx="180" cy="328" r="34" fill="#fff" stroke="%s" stroke-width="1.5"/>' % LINE)
    parts.append(f'<text x="180" y="334" text-anchor="middle" font-size="16" fill="{INK2}">耳门</text>')
    parts.append('<circle cx="580" cy="328" r="38" fill="#FBF3EE" stroke="%s" stroke-width="2"/>' % OCHRE)
    parts.append(f'<text x="580" y="324" text-anchor="middle" font-size="16" fill="{OCHRE}">闻性</text>')
    parts.append(f'<text x="580" y="344" text-anchor="middle" font-size="12.5" fill="{BROWN}">不动</text>')
    # 回旋箭头：从耳门向右再内弯回闻性
    parts.append('<g stroke="%s" stroke-width="2.4" stroke-linecap="round" fill="none">' % OCHRE)
    parts.append('<path d="M 218 328 C 320 292, 440 292, 540 322"/>')
    parts.append('<line x1="540" y1="322" x2="552" y2="330"/><line x1="540" y1="322" x2="548" y2="312"/>')
    parts.append('</g>')
    parts.append(f'<text x="380" y="360" text-anchor="middle" font-size="13.5" fill="{OCHRE}">旋倒闻机，不向外逐声，返闻能闻之性</text>')
    # 底部六重销落
    steps = ["入流亡所", "闻所闻尽", "尽闻不住", "觉所觉空", "空觉极圆", "空所空灭"]
    bw = 92
    x0 = 96; y0 = 418; gap = 8
    for i, s in enumerate(steps):
        x = x0 + i * (bw + gap)
        parts.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="44" rx="8" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x+bw/2}" y="{y0+28}" text-anchor="middle" font-size="13.5" fill="{INK2}">{s}</text>')
        if i < len(steps) - 1:
            parts.append(f'<text x="{x+bw+gap/2}" y="{y0+29}" text-anchor="middle" font-size="15" fill="{BROWN}">›</text>')
    parts.append(f'<text x="380" y="496" text-anchor="middle" font-size="14" fill="{OCHRE}">生灭既灭 · 寂灭现前，十方圆明</text>')
    parts.append('</svg>')
    return "\n".join(parts)

# ---------- 图七：五阴销尽·理顿事渐 ----------
def fig_wuyin():
    W, H = 760, 588
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                 f'font-family="{SERIF}" font-size="15" fill="{INK}">')
    parts.append(f'<rect width="{W}" height="{H}" fill="{PAPER2}"/>')
    parts.append(f'<text x="380" y="52" text-anchor="middle" font-size="24" letter-spacing="6" fill="{INK}">五阴销尽 · 理顿事渐</text>')
    parts.append(f'<text x="380" y="78" text-anchor="middle" font-size="13" letter-spacing="2" fill="{BROWN}">五阴五妄想成；理则顿悟乘悟并消，事非顿除因次第尽</text>')
    # 五层：色受想行识，由粗实到细密，填充由实到虚
    layers = [
        ("色　坚固第一妄想", "心想醋味口中涎生，色身坚固", "#FBF3EE"),
        ("受　虚明第二妄想", "临高想心令形酸涩，顺益违损", "#F7F0E8"),
        ("想　融通第三妄想", "寤即想心寐为诸梦，念虑使身", "#F3ECE2"),
        ("行　幽隐第四妄想", "运运密移甲长发生，念念不停", "#EFE8DC"),
        ("识　罔象第五妄想", "湛不摇中念念受熏，如急流水", "#EBE3D6"),
    ]
    x0, w, h, gap, y0 = 178, 404, 56, 15, 128
    for i, (name, note, fill) in enumerate(layers):
        y = y0 + i * (h + gap)
        parts.append(f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="9" '
                     f'fill="{fill}" stroke="{LINE}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x0+20}" y="{y+25}" font-size="16.5" fill="{INK}">{name}</text>')
        parts.append(f'<text x="{x0+20}" y="{y+45}" font-size="12.5" fill="{BROWN}">{note}</text>')
        # 右侧序号（销尽由色除起）
        parts.append(f'<text x="{x0+w-18}" y="{y+34}" text-anchor="end" font-size="15" fill="{OCHRE}">{i+1}</text>')
    # 右侧向上大箭头：灭从色除·因次第尽（由色先除，逐层销向识尽）
    ax = 628
    parts.append(f'<g stroke="{OCHRE}" stroke-width="2.6" stroke-linecap="round" fill="none">')
    parts.append(f'<line x1="{ax}" y1="{y0+5* (h+gap)-gap}" x2="{ax}" y2="{y0+18}"/>')
    parts.append(f'<line x1="{ax}" y1="{y0+18}" x2="{ax-9}" y2="{y0+32}"/>')
    parts.append(f'<line x1="{ax}" y1="{y0+18}" x2="{ax+9}" y2="{y0+32}"/>')
    parts.append('</g>')
    parts.append(f'<text x="{ax+16}" y="{y0+150}" font-size="13.5" fill="{OCHRE}">灭从色除</text>')
    parts.append(f'<text x="{ax+16}" y="{y0+170}" font-size="13.5" fill="{OCHRE}">因次第尽</text>')
    # 左侧：生因识有（顺生，由色积到识）
    parts.append(f'<text x="120" y="{y0+150}" text-anchor="middle" font-size="13.5" fill="{BROWN}">生因识有</text>')
    parts.append(f'<text x="120" y="{y0+170}" text-anchor="middle" font-size="13.5" fill="{BROWN}">由色积识</text>')
    # 左下：理则顿悟
    parts.append(f'<rect x="178" y="496" width="196" height="58" rx="9" fill="#FBF3EE" stroke="{OCHRE}" stroke-width="2"/>')
    parts.append(f'<text x="276" y="522" text-anchor="middle" font-size="16" fill="{OCHRE}">理则顿悟 · 乘悟并消</text>')
    parts.append(f'<text x="276" y="544" text-anchor="middle" font-size="12.5" fill="{BROWN}">见地一时明，妄元无因</text>')
    # 右下：事非顿除
    parts.append(f'<rect x="386" y="496" width="196" height="58" rx="9" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
    parts.append(f'<text x="484" y="522" text-anchor="middle" font-size="16" fill="{INK2}">事非顿除 · 因次第尽</text>')
    parts.append(f'<text x="484" y="544" text-anchor="middle" font-size="12.5" fill="{BROWN}">习气渐除，非一悟了事</text>')
    parts.append(f'<text x="380" y="580" text-anchor="middle" font-size="13.5" fill="{BROWN}">本觉妙明本自圆净，迷则妄生，悟则除妄，圆满菩提归无所得</text>')
    parts.append('</svg>')
    return "\n".join(parts)

(OUT / "qixin.svg").write_text(fig_qixin(), encoding="utf-8")
(OUT / "budong.svg").write_text(fig_budong(), encoding="utf-8")
(OUT / "huan.svg").write_text(fig_huan(), encoding="utf-8")
(OUT / "qida.svg").write_text(fig_qida(), encoding="utf-8")
(OUT / "zhuo.svg").write_text(fig_zhuo(), encoding="utf-8")
(OUT / "erguan.svg").write_text(fig_erguan(), encoding="utf-8")
(OUT / "wuyin.svg").write_text(fig_wuyin(), encoding="utf-8")
print("ok", list(p.name for p in OUT.glob("*.svg")))
