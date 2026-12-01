# -*- coding: utf-8 -*-
"""把《楞严经》md 母本编译成单文件 HTML 阅读版（无外链、无脚本）。
用法：python3 scripts/build_html.py
输入：book/润泽说-道可道之楞严经·通释.md
输出：book/楞严经·阅读版.html
"""
import pathlib, re, subprocess, sys, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import daokedao_book as kit

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOOK = ROOT / "book"
MD = BOOK / "润泽说-道可道之楞严经·通释.md"
OUT = BOOK / "楞严经·阅读版.html"
TMP = pathlib.Path("/tmp/lengyan_src.md")
BODY_TMP = pathlib.Path("/tmp/lengyan_body.html")

# ---------- 节号 / 卷次映射 ----------
_CN = {'零':0,'一':1,'二':2,'三':3,'四':4,'五':5,'六':6,'七':7,'八':8,'九':9}
def cn2num(s):
    if '十' in s:
        a,b = s.split('十')
        return (_CN[a] if a else 1)*10 + (_CN[b] if b else 0)
    return _CN[s]

VOL_RANGES = [(1,9,'卷一'),(10,16,'卷二'),(17,21,'卷三'),(22,26,'卷四'),
              (27,32,'卷五'),(33,36,'卷六'),(37,40,'卷七'),(41,46,'卷八'),
              (47,52,'卷九'),(53,56,'卷十')]
def vol_of(n):
    for a,b,name in VOL_RANGES:
        if a <= n <= b: return name
    return ''

src = MD.read_text(encoding="utf-8")

# ---------- 1) 预处理 ----------
src = re.sub(r"^---\n.*?\n---\n", "", src, count=1, flags=re.S)
src = src.replace("# 润泽说 道可道之楞严经\n## 《大佛顶首楞严经》通释\n", "")
src = re.sub(r"## 目录\n.*?\n---\n", "", src, count=1, flags=re.S)
src = src.replace("\n---\n# ", "\n\nSPLIT\n\n# ")
# 附录 / 小结 内的二级小标题降为三级
src = re.sub(r"^## ((?:体例[^\n]*|目录|前言)[^\n]*)",
             r"### \1", src, flags=re.M)
src = re.sub(r"^# (卷第[一二三四五六七八九十]+|后记|附录)", r"## \1", src, flags=re.M)
src = src.replace("\nSPLIT\n", "\n\n---\n")

# ---------- FIG 占位符替换（pandoc 前，避免注释被吞） ----------
FIG_CAP = {
    "qixin": ("图一　七处征心：七番退守，皆被勘破",
              "看图要看：外圈七处是阿难一步步退守的位置，赭叉表示「无有是处」；中心推求识心了不可得，不是另立一处真心。"),
    "budong": ("图二　见性不动：境动而性不动",
               "看图要看：两番勘验——手自开合见无舒卷，头自动摇见无所动；中间不动之带是见性，无舒卷无摇动；动者是根身境尘，不动者是性，认物为己方自取流转。"),
    "huan": ("图三　八还辨见：八相各还，见性无还",
             "看图要看：外圈明、暗、通、拥、缘、空、尘、霁八相各还本因，连线可还；中心见性无处可还，不汝还者非汝而谁。"),
    "qida": ("图四　七大性真圆融：地水火风空见识皆如来藏",
             "看图要看：外圈地、水、火、风、空、见、识七大寄缘现前，中心如来藏性真圆融；迷时分析为七，悟时一体圆融。"),
    "zhuo": ("图五　五浊相织·澄浊还清：因地心不生灭",
             "看图要看：外圈劫、见、烦恼、众生、命五浊如尘投水相织，中心因地心依不生灭圆湛性；静深不动则沙土自沉、清水现前。"),
    "erguan": ("图六　反闻闻自性·旋倒闻机：顺流逐尘，逆流返性",
               "看图要看：上带声尘顺流到耳门是随声流转；下带旋倒闻机，由耳门内返照不动闻性；底部六重销落直至生灭既灭、寂灭现前。"),
    "wuyin": ("图七　五阴销尽·理顿事渐：灭从色除，因次第尽",
              "看图要看：五层色受想行识由粗实到细密；右侧向上箭头是灭从色除、由色先除逐层销尽，左侧生因识有是由色积到识；左下理则顿悟是见地一时明，右下事非顿除是习气渐除，悟后仍须次第尽。"),
    "liujie": ("图八　六结巾喻：一巾六结，结心而解",
              "看图要看：上一巾是一真如本性，绾成眼耳鼻舌身意六结；左框左右牵巾向外推拉不解，右框当于结心脱粘、解即分散；下由人空而法空、俱空不生，方得无生法忍。"),
    "renzei": ("图九　认贼为子：前尘影事非真心",
              "看图要看：左框前尘虚妄相想（贼）被认作真心（子），离尘无体、随尘变灭；右框离前尘有分别性，离尘独存即真汝心；底勘验标尺是离尘有无体。"),
    "keichen": ("图十　客尘二义：不住名客，摇动名尘",
              "看图要看：上排客（行客投旅亭、宿食毕即行、不住）对主人（安住无所往）；下排尘（日光隙中摇动）对虚空（澄寂不动）；所贵在识得主与虚空，不在赶客拂尘。"),
    "haifu": ("图十一　大海浮沤·因指见月：弃海认沤，执指亡月",
              "看图要看：上澄清百千大海是全体真心，独认一浮沤为全潮即弃海认沤、迷中倍人；下以手指月，当因指看月，执指为月则既亡月轮亦亡指。"),
    "mitou": ("图十二　迷头认影·衣中如意珠：本头不失，衣珠本具",
              "看图要看：左迷头认影——照镜爱镜中头、嗔己头不见而狂走，狂歇头非外得、本头不失；右衣中如意珠——衣里系珠不自觉、穷露乞食而珠不曾失，智者指示方悟；迷无因、悟无得。"),
    "nianfo": ("图十三　大势至念佛三昧：都摄六根，净念相继",
              "看图要看：左眼耳鼻舌身意六根都摄收摄，汇向净念相继，进而得三摩地、念佛三昧第一；底如母忆子、子忆母如母忆，忆佛念佛现前当来必定见佛。"),
    "sechan": ("图十四　四禅层级·五不还天（色界）",
              "看图要看：初禅离生喜乐（梵众梵辅大梵）、二禅定生喜乐（少光无量光光音）、三禅离喜妙乐（少净无量净遍净）、四禅舍念清净（福生福爱广果无想）；底五不还天（无烦无热善见善现色究竟）；四禅皆世间定，非真三摩地。"),
    "qingsiang": ("图十五　情想分界·六道升沉",
              "看图要看：上纯想即飞升天，下纯情即沉阿鼻，由纯想→情少想多→情想均等→情多想少→七情三想→九情一想→纯情七档；想多轻举、情多沉坠，自业自感。"),
    "zhukey": ("图十六　五阴主客：主明则客退",
              "看图要看：中央五阴主人即妙觉真心，四周阴魔、天魔、鬼神、魑魅皆为客；主人迷则客得其便，当处禅那觉悟无惑、阴消入明，群邪自销殒。"),
    "shierlei": ("图十七　十二类生·业感十二分位",
              "看图要看：一分四生（卵胎湿化）、二分色想（有色无色有想无想）、三分非色非想（非有色非无色非有想非无想）；各由颠倒乱想业因和合，非博物分类，神鬼土木金石皆在其中。"),
    "sanjie": ("图十八　三界总览：欲界·色界·无色界",
              "看图要看：上无色界四空天（空处识处无所有非想非非想）、中色界四禅十八天、下欲界六天并接六道；三界皆有漏世间，天福尽还堕，非究竟涅槃。"),
    "shijie": ("图十九　世界相续：妄明劳久次第成轮",
              "看图要看：风轮（相待成摇）→金轮（坚明立碍）→火光（风金相摩）→水轮（宝明生润），火腾水降立坚成海山草木；交妄发生递相为种，世界相续。"),
    "minghui": ("图二十　四种清净明诲：戒定慧与断婬杀盗妄",
              "看图要看：上摄心为戒→因戒生定→因定发慧；下四格断婬（蒸沙成饭）、断杀（塞耳大叫）、断偷（漏卮注水）、断大妄语（刻粪为香），各设譬明非本不成。"),
    "weici": ("图二十一　五十五位菩提路：从乾慧到等觉",
              "看图要看：自下而上乾慧地→十信→十住→十行→十回向→四加行→十地法云→等觉；位次是真精明深进的施设假名，非阶级爬梯；三增进成就五十五位真菩提路。"),
    "jizhong": ("图二十二　击钟辨闻：声有生灭，闻性常住",
              "看图要看：左声尘击则闻、消则绝，自有生灭；右闻性不随声有无，形寐闻性不昏、命终不灭；下一门深入脱粘内伏，六根互用，弃生灭守真常。"),
    "xiyin": ("图二十三　十习因·六交报",
              "看图要看：左婬贪慢嗔诈诳怨见枉讼十因，二习相磨成境；右见火、闻波、嗅气、味网、触山、思风六报，从六根交错而出；十因六果皆迷妄所造，先避其因。"),
    "sancheng": ("图二十四　三乘果位：声闻·缘觉·菩萨",
              "看图要看：声闻乘观四谛、果阿罗汉、自了生死；缘觉乘观十二因缘、果辟支佛、无佛世独悟；菩萨乘修六度万行、上求下化；声闻缘觉合称二乘，菩萨乘为大乘，归元性无二。"),
    "shibajie": ("图二十五　十八界：根尘识三处都无",
              "看图要看：左六根能取（取境之门）、中六尘所取（外境）、右六识了别；眼根色尘眼识……意根法尘意识，六支各相对合成一界。末行意根·法尘·意识即第六意识，依意根缘法尘；法尘是前五尘落谢留影，犹为分别影事。根尘识相待假立、三处都无，本非因缘非自然，其性即藏。"),
    "liuru": ("六入本如来藏：因尘发用，离尘无体",
              "看图要看：眼耳鼻舌身意六根，各对一对妄尘——眼对明暗、耳对动静、鼻对通塞、舌对甜苦淡、身对离合、意对寤寐生灭；因尘发起能缘之用，离尘毕竟无体。六入虚妄，非因缘非自然，其性即藏。与十二处、十八界成一组递进：由根到根尘，再到根尘识。"),
    "shierchu": ("十二处本如来藏：根尘相对，俱无处所",
              "看图要看：六根门（眼耳鼻舌身意）与六尘境（色声香味触法）两两相对成十二处；色与见、听与声、香与鼻、味与舌、触与身、法与意，谁生谁、谁来往，两相推破俱无处所。根尘相待假立，二处虚妄，其性即藏。"),
    "wuyin2": ("图二十六　五阴各以妄想为本：五譬喻显妄无来处",
              "看图要看：色瞪目狂花、受掌摩幻触、想醋梅出水、行瀑流相续、识频伽擎空；各喻五阴虚妄、无实来处，非从外非从内，当体即藏。与图七分工：图七讲灭尽次第，此图讲妄起譬喻。"),
    "sanjianci": ("图二十七　三渐次：除助因·刳正性·违现业",
              "看图要看：一除助因断五辛（外缘），二刳正性严持戒律断婬杀（正性），三违现业不缘六尘、反流全一获无生法忍（现业）；由外及内层层增进。"),
    "erzhang": ("图二十八　二障：烦恼障·所知障",
              "看图要看：烦恼障贪瞋痴等、障解脱令轮回；所知障分别所知境的无明习气、障一切种智碍菩提；二障合缚，修证断除方开道眼、见寂常心性。"),
    "ergen": ("图二十九　二种根本：真妄二门",
              "看图要看：生死根本是攀缘心逐尘分别、执为自性（妄）；涅槃根本是识精元明、能生诸缘不为诸缘遗没（真）；迷时攀缘即生死，悟时元明即涅槃，只在迷悟之别，不在两处。"),
    "xiangxu": ("图三十　众生相续·业果相续：四生受生·三贪为本",
              "看图要看：上四生——卵想生、胎情有、湿合感、化离应，同业相缠、同想成爱受生；下三贪——欲贪想爱同结、杀贪递相吞食、盗贪负命还债，杀盗婬为业果根本；三续皆从妄见生，终而复始。"),
    "tongguan": ("图三十一　二十五圆通·分门陈悟",
              "看图要看：六尘门（声色香味触法）、根门（眼鼻舌身意耳）、七大（火地水风空识），各举所契圣众；各就一门脱粘通脱，门门归元，非择一弃余。"),
    "guangde": ("图三十二　观音功德：三十二应·十四无畏·四不思议",
              "看图要看：三十二应随类现身说法，十四无畏拔苦恼众生诸难、离贪嗔痴，四不思议现形说咒、满所求；三者皆从闻熏闻修金刚三昧无作妙力出，圆通本根自然流露，非别修神通。"),
    "wuyinmo": ("图三十三　五阴区宇·魔境销落总览",
              "看图要看：色阴坚固妄想·十善境界超劫浊，受阴虚明妄想·十阴魔超见浊，想阴融通妄想·十鬼附人超烦恼浊，行阴幽隐妄想·十外道狂解超众生浊，识阴罔象虚无妄想·十妄执超命浊；魔境皆用心交互，主明客退，不作圣心圣解，五阴尽五浊超越。"),
    "seyinjing": ("色阴十种善境：功用暂得，非为圣证",
              "看图要看：出碍、出蛲蛔、闻法、见毘卢千佛、虚空七宝、暗室见物、四肢草木、山河佛国、远见市井、邪心魑魅十境，皆色阴坚固妄想的定中功用；不作圣心名善境界，一作圣解即受群邪。与受阴十魔、想阴十鬼、行阴十外道、识阴十妄执对称成五阴组。"),
    "shouyinmo": ("受阴十种阴魔：过度情绪引魔，作圣解则沦坠",
              "看图要看：悲、狂、忆、知足、忧愁、喜乐、我慢、轻清、空、欲十魔，各由受阴一种过度情绪所引；功用抑摧过越，悟则无咎、久自消歇，一执为圣证魔入心腑。与想阴十鬼、行阴十外道、识阴十妄执对称，皆五阴用心交互所现。"),
    "xiangyingui": ("想阴十种鬼附：贪求善巧，飞精著身",
              "看图要看：怪、魃、魅、蛊毒、疠、大力、城隍鬼神、精魅、灵、天魔十类，各由一种贪求（善巧、经历、契合、辩析、冥感、静谧、宿命、神通、深空、永岁）引天魔飞精附人；本人不觉魔著反自言涅槃，先觉不入轮回，迷惑谓登圣则大妄语堕无间。"),
    "guanhe": ("图三十四　观河显见不灭：变者受灭，不变者无生灭",
              "看图要看：上变者身面，童年润泽、长成充满、颓龄枯皱，念念迁谢受灭；下不变者见精，三岁至六十二观河之见无童耄之别；面虽皱而见未曾皱，生死只在变者，不变者不受生死。"),
    "erwang": ("图三十五　二妄见：别业独见·同分共见",
              "看图要看：别业如一人目眚夜见灯圆影，唯眚人独见；同分如一国同感恶缘同见二日两月，彼国不见；影见俱眚而见眚者非病，本觉觉缘非眚，幻相其性即妙觉明体、本如来藏。"),
    "zhuanwu": ("图三十六　显见周遍·转物",
              "看图要看：方器方空、圆器圆空，空体无方随器现方，见性无舒缩、大小属前尘；迷则迷己为物、为物所转，悟则能转物、身心圆明、一毛端含十方；大小不在见上，在迷悟上。"),
    "poibian": ("图三十七　二边遣荡：非因非缘非自然",
              "看图要看：左遣是见非见——物中无一是见、亦无非见，如第二月非体非影；右遣因缘自然——非因非缘亦非自然，如撮摩虚空徒劳；终归无非不非、无是非是，离一切相即一切法，见见之时见非是见。"),
    "wenxuan": ("图三十八　文殊拣选·三真实证耳根独胜",
              "看图要看：圆真实——十方击鼓一时俱闻；通真实——隔垣遐迩俱闻，五根不齐闻独通；常真实——声无未灭、声有非生，生灭圆离闻性常存；此方真教体在音闻，旋倒闻机、反闻闻自性，一根返源六根解脱，观世音为最。"),
    "shixian": ("图三十九　十种仙：别修妄念存想固形",
              "看图要看：地行服饵、飞行草木药、游行金石、空行动止、天行津液、通行精色、道行咒禁、照行思念、精行交媾、绝行变化；各依一坚固所依炼心，寿千万岁仍轮回，不修三昧报尽还来散入诸趣。"),
    "shierxiang": ("图四十　三十二大人相：福慧圆满所感",
              "看图要看：依《长阿含经》所记三十二相，自足安平满、千辐轮相、手足网缦……至眉间白毫、顶有肉髻；佛与转轮圣王俱有，是福慧圆满所感的身相，非凡夫美丑之美。阿难见此相非欲爱所生而起信，妙相只是入道之缘，不是所执之的。"),
    "jiuci": ("图四十一　九次第定：四禅四空灭尽定，得定未破执",
              "看图要看：初四禅属色界根本定——初禅离生喜乐、二禅定生喜乐、三禅离喜妙乐、四禅舍念清净；次四无色定——空无边处、识无边处、无所有处、非想非非想处；第九灭尽定（灭受想定）。前八定皆有漏世间定，境界再深未破执，仍属轮回摄；虽次第得定，执生死妄想为真，仍漏未尽、不成阿罗汉。"),
    "waidao": ("图四十二　行阴十种外道：定中起计度，以迷为解",
              "看图要看：二无因、四遍常、一分常、四有边、不死矫乱、死后有相、死后无相、死后俱非、七断灭、五现涅槃，十类皆行阴用心交互，于圆扰动元起计度，把定境局部执为常、因、边、涅槃；非哲学学派，以迷为解自言登圣即成大妄语，堕无间狱。"),
    "shizhi": ("图四十三　识阴十种妄执：未足生满足，中途成狂",
              "看图要看：因所因、能非能、常非常、知无知、生无生、归无归、贪非贪、真无真、定性声闻、定性辟支，十执各成伴侣、生某一种；皆识阴用心交互，于寂灭精妙未圆起执，于未足中生满足证，不回心即缠空种、天魔种。"),
    "ruzang": ("图四十四　如来藏不变随缘：五阴六入十二处十八界七大皆藏性现相",
              "看图要看：中心如来藏是常住妙明、不动周圆的妙真如性，体不变；外圈五阴、六入、十二处、十八界、七大，皆是藏性随缘所现之相。相虽妄而性真，幻相之性即藏，不是幻相之外另有一藏；生灭去来、迷悟死生于藏性中了无所得。"),
    "yinnan": ("淫席之难 · 启请最初方便",
              "看图要看：五节点由独游乞食到启请方便；赭标淫难、绿标救护。多闻未至道力故被境转，所请不是再闻义理，而是止定入手的奢摩他、三摩、禅那。"),
    "sidahe": ("破四大和合 · 性色真空",
              "看图要看：地水火风四圆各寄缘、无实来处，中心性色真空、性空真色；破的是「四大实有和合实体」之执，四大缘起宛然，非拨无四大。"),
    "xinbian": ("心遍十方 · 身如浮沤",
              "看图要看：左心精遍圆、含裹十方是性遍法界，右父母身如微尘浮沤、起灭无从；底条「烁迦啰心无动转」是悟后发愿，愿与悟相续。"),
    "miwuyin": ("迷无因 · 七大圆融",
              "看图要看：迷人聚落、翳人空花、金矿木灰、水中日影四喻；迷本无根、不因迷有不因悟出，悟后不更迷，一性应现、小大不相碍。"),
    "liuchenmen": ("六尘门圆通 · 各随所契",
              "看图要看：声香味触法六尘门各有所契圣众；迷时尘为碍、悟时尘即圆通门，门无胜劣、人有所契，非一门独胜。"),
    "daochang": ("持戒诵咒 · 建立道场",
              "看图要看：戒、咒、愿三助缘次第；坛相是助缘，戒净愿真为本，咒力冥资不替人修行。"),
    "zhuxin": ("佛顶神咒 · 咒心总持",
              "看图要看：中心陀罗尼一字含无量义，三向外出生诸佛、降魔制外、散五逆无间沙聚；总持梵音不翻字义，持咒前提是发心求菩提。"),
    "qianhui": ("乾慧地 · 修行渐次",
              "看图要看：乾慧为渐次第一步，二转依是转迷，识二颠倒因则颠倒不生；四十四心、五十五位是施设假名，非爬阶梯、非新得。"),
    "shixin": ("十信 · 十住",
              "看图要看：左十信心行、右十住阶位；乾慧心中真妙流入、中中流入如莲开敷，同一精明深进，灌顶住犹非究竟。"),
    "hugong": ("诸根互用 · 归无所得",
              "看图要看：六根环绕识阴尽中心，一根具根之用、见闻通邻；如净琉璃内含宝月，圆满菩提本自具足，修唯除妄、归无所得。"),
}
def _fig(m):
    key = m.group(1)
    svg = (ROOT / "scripts" / "fig" / f"{key}.svg").read_text(encoding="utf-8")
    cap, note = FIG_CAP[key]
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    w, h = (float(vb.group(1)), float(vb.group(2))) if vb else (760, 588)
    pad = h / w * 100
    data = "data:image/svg+xml;utf8," + urllib.parse.quote(svg, safe="")
    bg = ('<div class="fig-bg" style="padding-bottom:%.2f%%;'
          'background-image:url(\'%s\')"></div>' % (pad, data))
    return ('<figure class="fig">%s<figcaption>%s<br><span>%s</span></figcaption></figure>'
            % (bg, cap, note))
src = re.sub(r"<!-- FIG:(\w+) -->", _fig, src)

# ---------- 名相词条检索索引（md 阶段按节归集） ----------
sec_order, sec_title, sec_terms = [], {}, {}
_cur = None
for _line in src.split("\n"):
    _mh = re.match(r"^## (第[一二三四五六七八九十]+节)\s*(.*)", _line)
    if _mh:
        _num = cn2num(_mh.group(1).replace("第", "").replace("节", ""))
        _cur = _num
        sec_order.append(_num)
        sec_title[_num] = _mh.group(2).strip()
        sec_terms.setdefault(_num, [])
        continue
    _mt = re.match(r"^- \*\*([^*]+)\*\*[:：]", _line)
    if _mt and _cur is not None:
        _term = _mt.group(1).strip()
        if _term not in sec_terms[_cur]:
            sec_terms[_cur].append(_term)

TMP.write_text(src, encoding="utf-8")

# ---------- 2) pandoc ----------
subprocess.run(["pandoc", str(TMP), "-f", "markdown+hard_line_breaks",
                "-t", "html5", "--no-highlight", "-o", str(BODY_TMP)], check=True)
body = BODY_TMP.read_text(encoding="utf-8")

# ---------- 3) 后处理 ----------
body = re.sub(r"<h([23])\s*\n\s*", r"<h\1 ", body)

heads = re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', body, flags=re.S)
sec_id = {}
groups = {name: [] for _, _, name in VOL_RANGES}
wide = []
for hid, raw in heads:
    txt = re.sub(r"<[^>]+>", "", raw).strip()
    txt = re.sub(r"\s+", " ", txt)
    m = re.match(r"^(第[一二三四五六七八九十]+节)\s+(.+)$", txt)
    if m:
        num = cn2num(m.group(1).replace("第", "").replace("节", ""))
        sec_id[num] = hid
        groups[vol_of(num)].append((hid, m.group(1).replace("第", "").replace("节", ""), m.group(2)))
    elif txt.startswith(("卷", "后记", "附录", "考辨")):
        wide.append((hid, txt))

# 目录：按卷折叠（默认收起），卷末小结与附录单列
_grp_html = []
for a, b, name in VOL_RANGES:
    items = groups[name]
    if not items:
        continue
    lis = "\n".join('<li><a href="#%s"><i>%s</i><span>%s</span></a></li>' % it for it in items)
    _grp_html.append('<details class="vol"><summary>%s<em>%d–%d</em></summary><ol>%s</ol></details>'
                     % (name, a, b, lis))
wide_html = "\n".join('<li class="wide"><a href="#%s"><i>·</i><span>%s</span></a></li>' % w for w in wide)
nav = "\n".join(_grp_html) + ('\n<ol class="wide-list">%s</ol>' % wide_html if wide_html else "")

# 名相检索索引
import json
_index, _seen = [], set()
for num in sec_order:
    for term in sec_terms.get(num, []):
        k = (num, term)
        if k in _seen:
            continue
        _seen.add(k)
        _index.append({"t": term, "s": sec_title.get(num, ""), "href": "#" + sec_id.get(num, "")})
INDEX_JSON = json.dumps(_index, ensure_ascii=False)

def part(m):
    hid, txt = m.group(1), re.sub(r"<[^>]+>", "", m.group(2)).strip()
    m2 = re.match(r"^(第[一二三四五六七八九十]+节)\s+(.+)$", txt)
    if not m2:
        return m.group(0)
    return ('<h2 class="part" id="%s"><span class="pn">%s</span>'
            '<span class="pt">%s</span></h2>') % (hid, m2.group(1), m2.group(2))

body = re.sub(r'<h2 id="([^"]+)">(.*?)</h2>', part, body, flags=re.S)
body = body.replace("<blockquote>", '<blockquote class="sutra">')
body = body.replace("<table>", '<table class="t">')

FAVICON = ("<link rel=\"icon\" type=\"image/svg+xml\" href=\"data:image/svg+xml,"
           "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' fill='%23994433'/%3E"
           "%3Ctext x='32' y='46' font-size='30' text-anchor='middle' "
           "fill='%23F7F4EE' font-family='serif'%3E%E6%A5%9E%3C/text%3E%3C/svg%3E\">")

CSS = """
:root{--paper:#F7F4EE;--paper2:#FCFAF6;--ink:#25211D;--ink2:#3B352F;--ochre:#994433;--brown:#7C6D5C;--line:#DCD5C8;}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);
  font-family:"Noto Serif SC","Songti SC","Source Han Serif SC",serif;
  -webkit-font-smoothing:antialiased;line-height:1.95;}
.page{max-width:780px;margin:0 auto;padding:56px 28px 80px;}

.toc{background:var(--paper2);border:1px solid var(--line);padding:22px 24px;margin-bottom:52px;}
.toc h4{margin:0 0 14px;font-size:13px;letter-spacing:.22em;color:var(--brown);font-weight:400;}
.toc ol{list-style:none;margin:0;padding:0;}
.toc li a{display:flex;gap:9px;align-items:baseline;text-decoration:none;color:var(--ink);
  font-size:14px;padding:5px 0;border-bottom:1px dotted #E4DDD0;}
.toc li a:hover{color:var(--ochre);}
.toc li.wide a{border-bottom:1px solid #E4DDD0;margin-top:6px;color:var(--brown);letter-spacing:.06em;}
.tag{display:inline-block;margin:0 0 18px;padding:3px 12px;font-size:12.5px;letter-spacing:.18em;color:var(--ochre);background:#F1EAE0;border:1px solid var(--line);border-radius:2px;}
.toc i{font-style:normal;font-size:11.5px;color:var(--ochre);min-width:20px;text-align:right;}

/* 名相检索 */
.toc .search{position:relative;margin:0 0 12px;}
.toc .search input{width:100%;padding:9px 12px;font-size:14.5px;color:var(--ink);
  background:var(--paper);border:1px solid var(--line);border-radius:6px;font-family:inherit;}
.toc .search input:focus{outline:none;border-color:var(--ochre);}
.sr{position:absolute;left:0;right:0;top:100%;margin-top:6px;background:var(--paper2);border:1px solid var(--line);
  border-radius:6px;box-shadow:0 6px 18px rgba(60,45,30,.14);max-height:320px;overflow:auto;z-index:30;}
.sr a{display:block;padding:8px 12px;text-decoration:none;color:var(--ink2);font-size:14px;border-bottom:1px dotted #EAE3D6;}
.sr a:hover{background:#F1EAE0;color:var(--ochre);}
.sr a .ss{display:block;font-size:12px;color:var(--brown);}
.sr .none{padding:10px 12px;font-size:13px;color:var(--brown);}

/* 折叠卷组 */
details.vol{border-top:1px solid #EAE3D6;}
details.vol:first-of-type{border-top:none;}
details.vol summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:baseline;
  padding:11px 2px;font-size:15px;font-weight:600;letter-spacing:.12em;color:var(--ink);}
details.vol summary::before{content:"▸";color:var(--ochre);font-size:12px;margin-right:8px;}
details.vol[open] summary::before{content:"▾";}
details.vol summary em{font-style:normal;font-size:12px;color:var(--brown);letter-spacing:.05em;}
details.vol ol{padding:2px 0 8px 18px;}
ol.wide-list{list-style:none;margin:10px 0 0;padding:0;border-top:1px solid #EAE3D6;}
ol.wide-list li.wide a{margin-top:0;}

/* 阅读进度条 */
#progress{position:fixed;top:0;left:0;height:2.5px;background:var(--ochre);width:0;z-index:50;}

h2{font-size:24px;font-weight:700;letter-spacing:.06em;margin:56px 0 24px;
  padding-top:20px;border-top:1px solid var(--line);}
h2::before{content:"";display:block;width:30px;height:2px;background:var(--ochre);margin:0 0 16px;}
h2.part{display:flex;flex-direction:column;gap:6px;padding-top:26px;margin-top:72px;}
h2.part::before{margin-bottom:14px;}
h2.part .pn{font-size:13px;font-weight:400;letter-spacing:.3em;color:var(--brown);}
h2.part .pt{font-size:27px;letter-spacing:.1em;}
h3{font-size:15px;font-weight:600;letter-spacing:.14em;color:var(--ochre);
  margin:30px 0 10px;display:flex;align-items:center;gap:10px;}
h3::after{content:"";flex:1;height:1px;background:#EAE3D6;}

p{margin:0 0 1.02em;font-size:17px;color:var(--ink2);text-align:justify;}
ul{margin:0 0 16px;padding-left:0;list-style:none;}
li{font-size:16.5px;color:var(--ink2);margin-bottom:8px;padding-left:16px;position:relative;text-align:justify;}
li::before{content:"";position:absolute;left:0;top:.85em;width:5px;height:5px;background:#C9B7A4;border-radius:50%;}
ol{margin:0 0 16px;padding-left:1.8em;}
ol li{padding-left:0;}
ol li::before{content:none;}

blockquote.sutra{margin:24px 0 28px;padding:18px 22px;background:#FBF3EE;
  border-left:3px solid var(--ochre);}
blockquote.sutra p{margin:0 0 .62em;font-size:16px;line-height:2.05;color:#4A4139;letter-spacing:.03em;}
blockquote.sutra p:last-child{margin-bottom:0;}
blockquote.sutra p strong{color:var(--ochre);font-weight:600;}

table.t{width:100%;border-collapse:collapse;margin:14px 0 26px;font-size:14px;}
table.t th,table.t td{border:1px solid var(--line);padding:9px 11px;text-align:left;
  vertical-align:top;line-height:1.72;word-break:break-word;}
table.t th{background:#F1EAE0;font-weight:600;color:var(--ink);}
table.t td{color:var(--ink2);}

.foot{margin-top:68px;padding-top:24px;border-top:1px solid var(--line);text-align:center;
  font-size:13px;color:var(--brown);letter-spacing:.1em;line-height:2.1;}

@media (max-width:640px){
  .page{padding:30px 17px 54px;}
  .toc ol{grid-template-columns:1fr;}
  h2.part .pt{font-size:22px;}
  h2{font-size:21px;margin-top:42px;}
  p{font-size:16px;}
  li{font-size:15.3px;}
  table.t{font-size:12.5px;display:block;overflow-x:auto;white-space:nowrap;}
}

"""
CSS = CSS + kit.COVER_CSS + kit.FIG_CSS + """
figure.fig .fig-bg{width:100%;background-size:100% 100%;background-repeat:no-repeat;
  background-position:center;border:1px solid var(--line);background-color:var(--paper2);
  box-shadow:0 1px 4px rgba(60,45,30,.08);}
figure.fig svg{display:none;}
"""

HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
__FAVICON__
<title>润泽说 道可道之楞严经 · 阅读版</title>
<style>__CSS__</style>
</head>
<body>
<div class="page">
  <section class="cover">
    <div class="series">润 泽 说 · 道 可 道</div>
    <div class="stage">
      <div class="gatha l">用诸妄想<br>故有轮转</div>
      <div class="center">
        <h1>首楞严</h1>
        <div class="sub">《大佛顶首楞严经》通释</div>
        <div class="tag">卷 第 一</div>
        <div class="seal">楞</div>
      </div>
      <div class="gatha r">常住真心<br>性净明体</div>
    </div>
    <div class="meta"><span>唐般剌蜜帝译本</span><span>七处征心 · 十番显见</span><span>常住真心性净明体</span><span>二〇二六年十二月</span></div>
  </section>

  <div class="frontis">
    <div class="fseries">润 泽 说 · 道 可 道</div>
    <div class="ftitle">首楞严</div>
    <div class="fsub">《大佛顶首楞严经》通释</div>
    <div class="frule"></div>
    <div class="fname">润　泽　著</div>
    <div class="fmeta">底本　唐中天竺沙门般剌蜜帝译，房融笔受（CBETA T19n0945）<br>体例　十卷 · 每节六段 · 历代诸说小栏<br>范式　七处征心 · 十番显见 · 奢摩他三摩禅那<br>版本　v1.0.2 · 二〇二六年十二月</div>
    <div class="fseal">楞</div>
  </div>
  <nav class="toc"><h4>目　录</h4><div class="search"><input id="q" type="text" autocomplete="off" placeholder="检索名相、人物、概念…"><div class="sr" id="sr" hidden></div></div>__NAV__</nav>
  <main>__BODY__</main>
  <div class="foot">润泽说 道可道之楞严经 · 通释<br>认贼为子，故受轮转；识取元明，方归寂常</div>
</div>
<div id="progress"></div>
<script>__JS__</script>
</body>
</html>"""

JS = """
(function(){
var INDEX = __INDEX__;
var q = document.getElementById('q'), sr = document.getElementById('sr');
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function render(list){
  if(!list.length){sr.innerHTML='<div class="none">无相近条目</div>';sr.hidden=false;return;}
  sr.innerHTML=list.slice(0,40).map(function(x){return '<a href="'+x.href+'">'+esc(x.t)+'<span class="ss">'+esc(x.s)+'</span></a>';}).join('');
  sr.hidden=false;
}
q.addEventListener('input',function(){
  var v=q.value.trim().toLowerCase();
  if(!v){sr.hidden=true;sr.innerHTML='';return;}
  render(INDEX.filter(function(x){return x.t.toLowerCase().indexOf(v)>=0 || x.s.toLowerCase().indexOf(v)>=0;}));
});
document.addEventListener('click',function(e){if(!sr.contains(e.target)&&e.target!==q) sr.hidden=true;});
var bar=document.getElementById('progress');
function upd(){var h=document.documentElement;var p=h.scrollTop/(h.scrollHeight-h.clientHeight||1);bar.style.width=(p*100)+'%';}
window.addEventListener('scroll',upd,{passive:true});upd();
})();
"""
JS = JS.replace("__INDEX__", INDEX_JSON)

html_out = (HTML.replace("__CSS__", CSS).replace("__NAV__", nav)
            .replace("__BODY__", body).replace("__FAVICON__", FAVICON)
            .replace("__JS__", JS))
OUT.write_text(html_out, encoding="utf-8")
print("ok", len(html_out), "chars |", len(sec_order), "节 |", len(_index), "词条索引 |", OUT)
