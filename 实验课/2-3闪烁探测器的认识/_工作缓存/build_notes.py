# -*- coding: utf-8 -*-
import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = r"D:\learn\辐射探测与测量课程资料\实验课\2-3闪烁探测器的认识"
TARGET = os.path.join(BASE, "课堂笔记—闪烁探测器的认识.docx")

doc = Document()
sec = doc.sections[0]
sec.page_width = Inches(8.27)
sec.page_height = Inches(11.69)
sec.top_margin = Inches(0.95)
sec.bottom_margin = Inches(0.95)
sec.left_margin = Inches(0.98)
sec.right_margin = Inches(0.98)

def style_run(run, size=10.5, bold=False, east='宋体', west='Times New Roman', color=(0, 0, 0)):
    run.font.name = west
    run._element.rPr.rFonts.set(qn('w:eastAsia'), east)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(*color)

def title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    style_run(p.add_run(text), size=16, bold=True, east='黑体')

def subtitle_info(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(10)
    style_run(p.add_run(text), size=9.5, color=(90, 90, 90))

def h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    style_run(p.add_run(text), size=13, bold=True, east='黑体', color=(31, 78, 121))

def h2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    style_run(p.add_run(text), size=11, bold=True, east='黑体')

def item(text, bold_lead=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.38
    if bold_lead:
        style_run(p.add_run(bold_lead), size=10.5, bold=True)
    style_run(p.add_run(text), size=10.5)

def shade(cell, color='D9D9D9'):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:fill'), color)
    tcPr.append(shd)

def no_indent(cell):
    pPr = cell.paragraphs[0]._p.get_or_add_pPr()
    ind = pPr.find(qn('w:ind'))
    if ind is None:
        ind = OxmlElement('w:ind')
        pPr.append(ind)
    ind.set(qn('w:firstLine'), '0')
    ind.set(qn('w:firstLineChars'), '0')

def set_cell_margins(table, top=50, bottom=50, left=75, right=75):
    tblPr = table._tbl.tblPr
    tblCellMar = OxmlElement('w:tblCellMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tblCellMar.append(node)
    tblPr.append(tblCellMar)

def make_table(header, rows, center_cols=None):
    t = doc.add_table(rows=len(rows) + 1, cols=len(header))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_cell_margins(t)
    c_cols = set(center_cols if center_cols is not None else [0])
    for j, h in enumerate(header):
        c = t.rows[0].cells[j]
        c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        no_indent(c)
        style_run(c.paragraphs[0].add_run(h), size=9.8, bold=True, east='黑体')
        shade(c, 'D9E2F3')
    trPr0 = t.rows[0]._tr.get_or_add_trPr()
    trPr0.append(OxmlElement('w:tblHeader'))
    trPr0.append(OxmlElement('w:cantSplit'))

    for i, row in enumerate(rows, start=1):
        trPr = t.rows[i]._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))
        for j, val in enumerate(row):
            c = t.rows[i].cells[j]
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER if j in c_cols else WD_ALIGN_PARAGRAPH.LEFT
            c.paragraphs[0].paragraph_format.line_spacing = 1.25
            no_indent(c)
            style_run(c.paragraphs[0].add_run(val), size=9.5, bold=(j == 0))
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    return t

# ================= 课堂笔记正文 =================
title('闪烁体探测器的认识 · 课堂笔记')
subtitle_info('课程：辐射探测与防护实验（实验 2-3）｜结合课堂讲授、实验演示与实测数据整理')

h1('一、闪烁探测器的结构与工作原理')
item('闪烁体 + 反射层 + 光耦合剂（硅脂/硅油）+ 光电转换器件（PMT / SiPM）+ 分压器与前置放大器（射极跟随器）+ 暗盒与磁屏蔽壳。', '1. 组成部件：')
item('射线入射电离激发 → 受激态退激发射闪烁光子 → 反射收集并经硅脂耦合至光阴极 → 光电效应打出光电子 → 打拿极次级电子倍增（10⁵～10⁸ 倍）→ 阳极收集输出电脉冲。', '2. 五步物理过程：')
item('① 发射光谱为连续谱，必须与光阴极光谱响应曲线相匹配；② 闪烁体自身的发射光谱与吸收光谱不能重叠（减小自吸收）；③ 闪烁体与光阴极间涂硅脂以匹配折射率、增大全反射临界角，减少界面全反射光损失；④ 注意温度漂移对光产额的影响及低能区光产额的能量非线性。', '3. 光学耦合与光谱匹配要点（课堂重点）：')

h1('二、常见闪烁体分类与特性对比')
make_table(
    ['闪烁体类型', '类别', '核心物理特点与注意事项', '主要测量对象与功能'],
    [
        ['NaI(Tl) 碘化钠', '无机晶体', '光产额高（~38 ph/keV），成本低、易长成大晶体，自身本底极低；但易潮解，须密封封装；662 keV 分辨率约 7%～8%', 'γ 能谱与高灵敏度 γ 计数主力'],
        ['LaBr₃(Ce) 溴化镧', '无机晶体', '光产额极高（~63 ph/keV），衰减快（~16 ns），能量分辨率优异（2%～3%）；极易潮解、成本高，含 ¹³⁸La 与 ²²⁷Ac 内生本底', '中高分辨率 γ 能谱、快符合测量'],
        ['BGO 锗酸铋', '无机晶体', '密度高（7.13 g/cm³）、有效 Z 大，全能峰效率高、不潮解；但光产额低（~8 ph/keV），能量分辨率较差', '高能 γ 探测、PET 正电子成像'],
        ['GAGG(Ce)', '无机晶体', '化学性质稳定、不潮解，光产额较高，机械性能好，无内生放射性', '便携式 γ 谱仪、现代闪烁成像'],
        ['ZnS(Ag) 硫化锌', '无机粉末', '光产额极高，但多晶粉末层透明度差、有效厚度极薄（~mg/cm²），对 γ/β 不灵敏', '重带电粒子（如 ²⁴¹Am α）只能测计数，不能测能谱'],
        ['塑料闪烁体', '有机固体', '衰减极快（2～3 ns），易加工成大面积异形；有效 Z 低，测 γ 无全能峰仅有康普顿坪（用康普顿边缘标定）', 'β 测量、快时间符合、快中子探测（特制型可 PSD）'],
        ['有机液体闪烁体', '有机液体', '含氢丰富，具备显著快慢发光成分差异；内部有机溶剂有剧毒且易燃，因封装外壳阻挡不能直接测外源重带电粒子', '快中子测量与 n/γ 脉冲形状甄别；低能 β 内照射测量'],
    ],
    center_cols=[0, 1]
)

h1('三、光电转换倍增器件（PMT 与 SiPM）')
item('包含光阴极（K）、聚焦极（F）、多级打拿极（D₁～D₁₀）和阳极（A）。倍增系数 M ∝ U^(kn)，对高压波动极为敏感。', '1. 光电倍增管（PMT）核心性能：')
item('• 聚焦型（环状聚焦、直线聚焦）：电子渡越时间分散小、脉冲线性电流大，但增益对电压极敏感 → 适合快时间测量。\n• 非聚焦型（盒栅型、百叶窗型）：渡越时间分散较大，但总增益高、暗电流小 → 能量分辨率好，适合 γ 能谱测量。', '2. 聚焦型 vs 非聚焦型：')
item('光阴极与打拿极热电子发射（主要来源）、管内残余气体的电离与激发反馈、玻璃管座漏电流及工艺缺陷。', '3. 暗电流与噪声来源：')
item('严格遮光避光使用（通高压见强光会烧毁光阴极/阳极！）、做好磁屏蔽、严格核对高压极性；注意环境电磁场、温度变化和强辐照对增益稳定性的影响。', '4. 使用禁忌与环境影响：')
item('由大量工作在盖革模式的雪崩光电二极管微元并联组成，工作电压低（数十伏）、结构紧凑，最大优势是在强磁场环境下几乎不受影响（可替代 PMT 用于核磁兼容等场景）。', '5. 硅光电倍增管（SiPM）：')

h1('四、课堂实验演示与实测结论汇总')
h2('1. 接线与示波器波形观察（对比 G-M 计数管）')
item('探头低压电源接前置放大器（射极跟随器），高压电源接光电倍增管分压器。', '• 供电区分：')
item('脉冲上升时间约几百纳秒（ns），脉冲宽度约几微秒（μs）；最显著特征是脉冲幅度有高有低（正比于粒子在晶体内沉积的能量，故能测能谱），而 G-M 管输出脉冲幅度恒定（只能计数）。', '• 波形特征：')

h2('2. 实验一：NaI(Tl) 高压坪曲线与谱峰漂移（¹³⁷Cs，阈值 10 mV，t = 10 s）')
item('200～250 V 为阈值截止区（计数率仅 0.5～12.8 s⁻¹）→ 250～400 V 为快速上升区（倍增系数骤增，脉冲陆续越过阈值）→ 400～500 V 为计数坪区（5361.8 → 5478.4 s⁻¹，坪斜约 2.15%/100 V），工作高压选 450～500 V。', '• 全谱计数率规律：')
item('高压从 450 V → 480 V → 500 V 时，¹³⁷Cs 全能峰道址从 203.42 道 → 317.75 道 → 421.10 道显著右移。', '• 幅度谱漂移：')

h2('3. 实验二与实验三：NaI(Tl) 与 LaBr₃(Ce) 能谱特征及能量刻度对比')
make_table(
    ['对比维度', 'NaI(Tl) 实测结果（500 V）', 'LaBr₃(Ce) 实测结果'],
    [
        ['能量刻度公式', 'E = 1.6932·CH − 52.70 keV（R² = 0.9999）', 'E = 3.6413·CH − 1.58 keV（R² = 1.0000）'],
        ['¹³⁷Cs（661.7 keV）', 'CH = 421.10 道，R = 7.96%', 'CH = 182.15 道，R = 2.77%（锐利深谷）'],
        ['⁶⁰Co（1173 / 1333 keV）', 'R = 6.62% / 6.40%（双峰底部部分交叠）', 'R = 2.21% / 2.16%（双峰完全基线分离）'],
        ['²²Na（511 / 1275 keV）', 'R = 8.92% / 6.92%，高能端有 1785.5 keV 级联和峰', '高分辨双峰 + 清晰 1785.5 keV 级联符合和峰'],
        ['本底能谱来源', '环境本底为主（天然 ⁴⁰K 1460.8 keV、²¹⁴Bi 等）', '内生本底显著：① ¹³⁸La EC（35 keV Ba X 射线 + 1468 keV 符合峰）；② ¹³⁸La β⁻（789～1044 keV 连续带）；③ ²²⁷Ac 内生 α 猝灭峰群（2.8～3.6 MeVee）'],
    ],
    center_cols=[0]
)

h2('4. γ 能谱必考特征峰速查（课堂画图标注重点）')
item('子核内转换击出内层电子产生（如 ¹³⁷Cs 子体 ¹³⁷ᵐBa 在谱最左侧约 32 keV 的尖峰）。', '① 子核特征 X 射线峰：')
item('探头放入铅罐/铅屏蔽室后，源 γ 射线激发铅壁发射约 75～85 keV 的 Pb K 系特征 X 射线峰。', '② 铅屏蔽特征 X 射线峰：')
item('γ 射线经周围屏蔽体发生约 180° 大角度康普顿散射后再进入晶体形成，位于 170～220 keV 附近。', '③ 反散射峰：')
item('单次康普顿散射光子逃逸留下反冲电子连续谱，θ = 180° 最大反冲能量处形成陡峭的康普顿边。', '④ 康普顿坪与康普顿边：')
item('²²Na 等 β⁺ 源发射的正电子湮没产生一对 511.0 keV 光子；当 511.0 keV 与 1274.5 keV 级联光子同时进入晶体时，在最右侧形成 1785.5 keV 的和峰（高计数率下单一 661.7 keV 源也会出现截止于 2 倍道址的偶然堆积峰）。', '⑤ 511 keV 湮没峰与符合和峰：')

h1('五、中子探测与 n/γ 甄别专题（实验五调研重点）')
item('有机闪烁体发光含单重态快成分（数 ns）与三重态双分子湮没慢成分（数十～数百 ns）。快中子产生的反冲质子比电离 dE/dx 大，慢成分占比远高于 γ 康普顿电子。对同一电流脉冲做短门 Q_S 与长门 Q_L 积分，由甄别因子 PSD = (Q_L − Q_S) / Q_L 即可在二维图上分离快中子带（高 PSD）与 γ 带（低 PSD）。', '1. 电荷积分法（PSD 核心）：')
item('除电荷积分法外，还有脉冲整形零交叉时间法（ZCT）和飞行时间法（TOF，利用固定距离上 γ 光速先到、中子慢速后到的时间差，既能甄别 n/γ 又能测中子能谱）。', '2. 其他甄别与测谱方法：')
item('塑料闪烁体与液体闪烁体 Z 很低，测 γ 没有全能峰、只有康普顿坪，因此必须利用已知 γ 源（或中子源伴随 γ，如 ²⁴¹Am-Be 的 4.438 MeV γ）的康普顿边缘对等效电子能量（MeVee）进行刻度标定。', '3. 有机闪烁体能量标定技巧（课堂重点）：')

h1('六、关键公式速记')
item('E_c = E_γ / [1 + m_e c² / (2E_γ)]，E_b = E_γ − E_c = E_γ / [1 + 2E_γ / (m_e c²)]（m_e c² = 511.0 keV）', '1. 康普顿边与反散射峰：')
item('E = a·CH + b（最小二乘线性刻度）；R = FWHM / CH₀ × 100%（随能量升高近似按 1/√E 减小，即高能峰相对分辨率更优）', '2. 能量刻度与分辨率：')
item('PSD = (Q_L − Q_S) / Q_L；品质因数 FOM = S / (FWHM_n + FWHM_γ)', '3. 双门电荷积分甄别：')

h1('七、思考题核心速答')
item('全能峰效率与峰康比显著提高，单/双逃逸峰减弱，级联真符合和峰增强；但因光收集不均匀性增大，能量分辨率略变差，环境本底计数升高。', '1. 大尺寸 NaI(Tl) 晶体的影响：')
item('改用高光产额探测器（HPGe、LaBr₃）；涂硅脂改善光耦合、加高反射层、选非聚焦高增益低噪声 PMT；稳定高压于坪区、严格避光磁屏蔽与控温、控制计数率防堆积。', '2. 提高能量分辨率的方法：')
item('α 计数选薄窗 ZnS(Ag)、α 能谱选真空 α-PIPS；β 选低 Z 塑料闪烁体或液闪；γ 选 NaI(Tl)/LaBr₃/HPGe；热中子选 ³He/BF₃/⁶LiI，快中子选液闪或 PSD 塑闪。', '3. 不同射线的探测器选型：')
item('同时释放快中子与 4.438 MeV 伴随 γ（内部 α 与 59.5 keV γ 被包壳吸收）；液闪对 n 和 γ 均灵敏，定标器总计数同时包含快中子、伴随 γ 与本底；单靠定标器阈值不能甄别，需接 PSD（电荷积分/零交叉）或 TOF 系统甄别。', '4. ²⁴¹Am-Be 源与液闪测量：')
item('分普通塑闪、掺硼/锂加载型塑闪（兼测慢中子）和特制高染料浓度 PSD 塑闪；常规塑闪固态基质中三重态迁移率极低、慢成分差异微弱，不能做波形 n/γ 甄别，仅特制 PSD 塑闪可以。', '5. 塑料闪烁体类型与 PSD 能力：')

h1('八、实验安全与操作规范')
item('1. 闪烁晶体（尤其是 NaI、LaBr₃）脆且易潮解受损，观察拿取时务必轻拿轻放，严禁跌落碰撞。')
item('2. 有机液体闪烁体内部溶剂含剧毒且易燃，一旦发现异味或疑似渗漏，立即向指导教师汇报并按应急疏散路线撤离。')
item('3. 本实验涉及放射源，属教师演示实验，学生严禁擅自触碰放射源，全程停留在指定安全区域内，遵守时间、距离、屏蔽三原则。')

doc.save(TARGET)
print("NOTES SAVED SUCCESSFULLY:", TARGET)
