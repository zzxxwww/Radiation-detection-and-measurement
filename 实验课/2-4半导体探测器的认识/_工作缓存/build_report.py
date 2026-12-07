# -*- coding: utf-8 -*-
import shutil, os
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Twips
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = r"D:\learn\辐射探测与测量课程资料\实验课\2-4半导体探测器的认识"
TPL = os.path.join(BASE, "认知实验报告模板.docx")
TARGET = os.path.join(BASE, "实验报告—半导体探测器的认识.docx")
FIG = os.path.join(BASE, "_工作缓存", "figures")

shutil.copyfile(TPL, TARGET)
doc = Document(TARGET)

# ---------------- 工具函数 ----------------
def set_run(run, size=10.5, bold=False, east='宋体', west='Times New Roman', color=(0, 0, 0)):
    run.font.name = west
    run._element.rPr.rFonts.set(qn('w:eastAsia'), east)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(*color)

def para_format(p, before=0, after=80, line=300, align=None, first=None, first_chars=None, exact=False):
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after/20)
    if exact:
        pf.line_spacing = Pt(line/20)
    else:
        pf.line_spacing = line/240
    if align is not None:
        p.alignment = align
    pPr = p._p.get_or_add_pPr()
    ind = pPr.find(qn('w:ind'))
    if first is not None or first_chars is not None:
        if ind is None:
            ind = OxmlElement('w:ind'); pPr.append(ind)
        if first is not None:
            ind.set(qn('w:firstLine'), str(first))
        if first_chars is not None:
            ind.set(qn('w:firstLineChars'), str(first_chars))
    return p

def add_p(cell, text, kind='body'):
    p = cell.add_paragraph()
    r = p.add_run(text)
    if kind == 'body':
        para_format(p, after=80, line=300, first=480)
        set_run(r)
    elif kind == 'exp':
        para_format(p, after=80, line=300)
        set_run(r, bold=True)
    elif kind == 'sub':
        para_format(p, after=60, line=300)
        set_run(r, bold=True)
    elif kind == 'formula':
        para_format(p, after=80, line=300, align=WD_ALIGN_PARAGRAPH.CENTER)
        set_run(r)
    elif kind == 'caption':
        para_format(p, after=160, line=300, align=WD_ALIGN_PARAGRAPH.CENTER)
        set_run(r)
    return p

def add_figure(cell, fname, caption):
    p = cell.add_paragraph()
    para_format(p, before=60, after=40, line=300, align=WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run()
    r.add_picture(os.path.join(FIG, fname), width=Inches(5.7))
    add_p(cell, caption, 'caption')

def shade(cell, color='D9D9D9'):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:fill'), color)
    tcPr.append(shd)

def no_indent(cell):
    pPr = cell.paragraphs[0]._p.get_or_add_pPr()
    ind = pPr.find(qn('w:ind'))
    if ind is None:
        ind = OxmlElement('w:ind'); pPr.append(ind)
    ind.set(qn('w:firstLine'), '0'); ind.set(qn('w:firstLineChars'), '0')

def add_table(cell, header, rows, widths=None):
    t = cell.add_table(rows=len(rows)+1, cols=len(header))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    # 表头
    for j, h in enumerate(header):
        c = t.rows[0].cells[j]
        c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        no_indent(c)
        run = c.paragraphs[0].add_run(str(h))
        set_run(run, bold=True)
        shade(c)
    # 数据
    for i, row in enumerate(rows, start=1):
        trPr = t.rows[i]._tr.get_or_add_trPr()
        cs = OxmlElement('w:cantSplit'); trPr.append(cs)
        for j, val in enumerate(row):
            c = t.rows[i].cells[j]
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            no_indent(c)
            run = c.paragraphs[0].add_run(str(val))
            set_run(run)
    # 表头重复
    trPr0 = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement('w:tblHeader'); trPr0.append(th)
    return t

def clear_cell_keep_title(cell):
    paras = cell.paragraphs
    for p in paras[1:]:
        p._element.getparent().remove(p._element)

# ---------------- 封面表 ----------------
cover = doc.tables[0]
def set_cell_text(cell, text):
    p = cell.paragraphs[0]
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    run = p.add_run(text)
    set_run(run, size=10.5)

set_cell_text(cover.rows[0].cells[1], '半导体探测器的认识')
set_cell_text(cover.rows[10].cells[1], '核工楼102')
set_cell_text(cover.rows[10].cells[3], '十四周周三下午')
# 日期行
date_cell = cover.rows[12].cells[3]
set_cell_text(date_cell, '2026年  12 月  2 日')
date_cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT

# ---------------- 内容表 ----------------
t2 = doc.tables[1]
cells = [row.cells[0] for row in t2.rows]
for c in cells:
    clear_cell_keep_title(c)

# ===== 1 实验目的 =====
c = cells[0]
add_p(c, '（1）认识不同类型的半导体探测器，了解用于测量不同射线的半导体探测器的特征与区别。')
add_p(c, '（2）认识半导体探测器测量系统的组成部分。')
add_p(c, '（3）认识半导体探测器的工作条件、性能指标等。')

# ===== 2 实验原理及内容 =====
c = cells[1]
add_p(c, '（一）半导体探测器基本原理', 'sub')
add_p(c, '半导体探测器是一种工作在反向偏置状态下的 pn 结二极管，工作原理与气体电离室相似，只是用硅、锗等半导体材料取代了气体，实质上是一个固体电离室。无外加偏压时，pn 结内由于载流子扩散形成内建电场，结区存在一定厚度的耗尽层；外加反向偏压后，耗尽层加厚、结区电场增强，该耗尽层即探测器的灵敏区。')
add_p(c, '当射线入射到耗尽区时，射线与半导体材料相互作用，通过电离和激发产生电子-空穴对；电子和空穴在结区电场作用下分别向两极漂移，被电极收集而形成感生电荷，输出脉冲信号。当电子与空穴被完全收集时，脉冲幅度正比于入射粒子在耗尽区中损失的能量。在硅中产生一个电子-空穴对平均需要 3.60 eV，在锗中为 2.95 eV，远小于气体中产生一个离子对所需的约 30 eV，因此相同能量沉积产生的载流子数目多、统计涨落小，半导体探测器具有优异的能量分辨率。')
add_p(c, '半导体探测器类型较多：金硅面垒探测器和 α-PIPS 用于测量 α 等短射程重带电粒子；高纯锗（HPGe）主要用于 γ 能谱测量；Si(Li)、X-PIPS 用于低能 X 射线和低能 γ 测量；碲锌镉（CdZnTe）等化合物半导体可在室温下测量 γ 射线；此外还有 CVD 金刚石探测器、雪崩二极管等。')

add_p(c, '实验一：脉冲信号幅度随偏压的变化', 'exp')
add_p(c, '1.实验内容', 'sub')
add_p(c, '在测量室抽真空（约 19 Pa）、避光、放射源与探测器相距 1 cm 的条件下，以 ²⁴¹Am 作为 α 源（α 全能峰能量 5.486 MeV），用示波器观察 α-PIPS 输出脉冲信号幅度随偏压（0～50 V）的变化。')
add_p(c, '2.实验原理', 'sub')
add_p(c, '反向偏压决定耗尽层厚度和结区电场。偏压较低时耗尽层较薄，α 粒子的射程可能超出耗尽层，部分载流子在耗尽层外产生，不能被有效收集，信号幅度较小；随偏压升高，耗尽层厚度增大、电荷收集效率提高，信号幅度迅速增大；当灵敏区厚度大于 α 粒子在硅中的射程后，α 能量全部沉积在耗尽层内，信号幅度不再随偏压增加而趋于饱和。偏压为 0 时仍有信号输出，是因为 pn 结不加偏压时内建电场依然存在、零偏下仍有一定厚度的结区，α 产生的电子-空穴对被内建电场分离并收集，只是结区较薄、收集不完全，故信号幅度最小。')

add_p(c, '实验二：能谱随偏压的变化', 'exp')
add_p(c, '1.实验内容', 'sub')
add_p(c, '保持真空、1 cm 源距条件，用多道分析器测量不同偏压下的 ²⁴¹Am α 能谱，记录全能峰的中心道址、总计数与半高宽。')
add_p(c, '2.实验原理', 'sub')
add_p(c, '中心道址反映脉冲幅度即能量收集程度。低偏压下电荷收集不完全，道址低；随偏压升高收集趋于完全，道址增大并在电荷收集完全后趋于稳定。总计数反映探测到的粒子数目，偏压改变的只是能量沉积与收集情况，入射粒子数不变，故总计数理论上保持不变，实测的小幅波动属于统计涨落。半高宽反映峰的展宽，低偏压下电荷收集不完全且不均匀，峰较宽；随偏压升高收集效率提高、载流子收集差异减小，半高宽减小并趋于稳定。')

add_p(c, '实验三：充入空气改变气压', 'exp')
add_p(c, '1.实验内容', 'sub')
add_p(c, '偏压固定 50 V、源距 1 cm，向测量室内缓慢充入空气，在 870 Pa、6300 Pa、33000 Pa 和大气压下分别测量 α 能谱。')
add_p(c, '2.实验原理', 'sub')
add_p(c, 'α 粒子在空气中的射程为厘米量级，当源距小于 α 在各气压下的射程时，α 粒子均能到达探测器，因此总计数基本保持不变。随气压升高，空气密度增大，α 粒子在空气层中的能量损失增加，到达探测器时剩余能量减小，全能峰中心道址逐渐向低道方向移动。α 在空气中通过大量随机碰撞损失能量，能量损失存在统计涨落即能量歧离，气压越高、空气层越厚，能量歧离越严重，同时空气散射增强，故半高宽随气压升高而增大。')

add_p(c, '实验四：大气压下改变源距', 'exp')
add_p(c, '1.实验内容', 'sub')
add_p(c, '偏压 50 V、大气压条件下，将放射源与探测器的距离由 2 cm 增大到 7 cm，测量全能峰指标的变化。')
add_p(c, '2.实验原理', 'sub')
add_p(c, '放射源近似各向同性发射，探测器对源所张立体角随距离增大而减小，落在探测器上的粒子数近似按距离平方反比下降，总计数减少；同时 α 在空气中路径加长、能量损失增大，中心道址降低、半高宽增大。当源距接近并超过 α 在空气中的射程时，α 粒子在到达探测器前被空气全部吸收，总计数为 0，无全能峰。')

add_p(c, '实验五：放置 Al 样品', 'exp')
add_p(c, '1.实验内容', 'sub')
add_p(c, '真空（约 19 Pa）、源距 7 cm、偏压 50 V 条件下，在源与探测器之间分别放置 5 μm 和 10 μm 厚的 Al 样品，测量全能峰指标及能量分辨率。')
add_p(c, '2.实验原理', 'sub')
add_p(c, '真空条件下几何条件不变，α 粒子能够穿过薄 Al 箔，故总计数基本不变。α 在 Al 箔中损失能量，Al 箔越厚损失越大，中心道址越低；Al 内能量损失的统计涨落造成能量歧离，半高宽增大、能量分辨率 R=FWHM/E 变差。')
add_p(c, '²⁴¹Am 的 α 全能峰并非标准高斯分布，而呈左侧平滑、右侧近似垂直的形状，原因是 ²⁴¹Am 衰变发射的 α 粒子有三个能量分支：5.486 MeV（约 80%）、5.44 MeV（约 13%）、5.38 MeV（约 2%），三个能量接近的峰部分重叠，而探测器分辨率不足以将它们完全分开，低能分支叠加在主峰左侧形成平滑拖尾，主峰右侧因没有事件而呈陡直状。')

add_p(c, '实验六：HPGe 能量刻度与未知核素判别', 'exp')
add_p(c, '1.实验内容', 'sub')
add_p(c, '通过视频演示了解 HPGe 测量系统。利用 ¹³⁷Cs 和 ⁶⁰Co 全能峰的已知能量与中心道址进行能量刻度，再由未知核素全能峰中心道址（2108 道）推算其能量并判断核素。')
add_p(c, '2.实验原理', 'sub')
add_p(c, '多道分析器道址与射线能量在工作范围内呈线性关系，可写成 E=a·CH+b。利用已知能量的刻度源全能峰道址进行最小二乘拟合，确定刻度系数 a、b，再由未知核素全能峰道址推算其能量，并与已知核素的特征 γ 能量比对，即可判断核素种类。')

add_p(c, '实验七：Si(Li) 探测器观察特征 X 射线', 'exp')
add_p(c, '1.实验内容', 'sub')
add_p(c, '了解 Si(Li) 探测器（工作高压 −1000 V）。以 ²³⁸Pu 激发样品，其发射光子能量约 13～20 keV，观察 Cu 和 Pb 的特征 X 射线谱。')
add_p(c, '2.实验原理', 'sub')
add_p(c, '原子内层电子被击出后形成空位，外层电子向内层跃迁并发射特征 X 射线，其能量等于相应壳层结合能之差。当入射光子能量高于某壳层结合能时，才能击出该壳层电子并产生相应线系的特征 X 射线；因此特征 X 射线出现的系别由入射光子能量与各壳层结合能的相对大小决定。')

# ===== 3 主要实验仪器 =====
c = cells[2]
add_p(c, '实验一至实验五（α-PIPS 测量平台）', 'exp')
add_p(c, 'α-PIPS 探测器、半导体探测器 α 实验平台（测量室、真空系统、样品支架）、²⁴¹Am α 源、偏压电源、示波器、一体化能谱仪（含多道分析器、计算机）、NIM 机箱及电子学系统、5 μm 和 10 μm Al 样品。')
add_p(c, '实验六（HPGe 测量系统）', 'exp')
add_p(c, '高纯锗探测器、液氮制冷系统、铅屏蔽室、¹³⁷Cs 和 ⁶⁰Co 刻度源及未知源、一体化能谱仪、示波器。')
add_p(c, '实验七（Si(Li) 测量系统）', 'exp')
add_p(c, 'Si(Li) 探测器、高压电源（−1000 V）、²³⁸Pu 源、Cu 和 Pb 样品、多道分析器。')

# ===== 4 实验步骤及数据记录 =====
c = cells[3]
add_p(c, '实验一：脉冲信号幅度随偏压的变化', 'exp')
add_p(c, '1.实验步骤', 'sub')
add_p(c, '（1）连接 α-PIPS 探测器、偏压电源、示波器与一体化能谱仪，将 ²⁴¹Am 源放到样品支架上并对准探测器，源距 1 cm，测量室抽真空至约 19 Pa，采取避光措施。')
add_p(c, '（2）偏压先置于 0 V，调节示波器使脉冲波形清晰，读取并记录信号幅度。')
add_p(c, '（3）按 5 V、10 V、20 V、30 V、40 V、50 V 依次升高偏压，每个偏压下观察并记录脉冲幅度与波形，注意不得超过探测器允许的偏压上限。')
add_p(c, '2.数据记录', 'sub')
add_p(c, '表1 脉冲信号幅度随偏压变化记录表（信号幅度单位：mV）', 'caption')
add_table(c, ['偏压（V）', '0', '5', '10', '20', '30', '40', '50'],
          [['脉冲信号', '300', '537', '712', '775', '775', '775', '775']])

add_p(c, '实验二：能谱随偏压的变化', 'exp')
add_p(c, '1.实验步骤', 'sub')
add_p(c, '（1）保持真空、1 cm 源距条件，将探测器输出接入多道分析器，偏压置于 0 V 开始采集 ²⁴¹Am α 能谱。')
add_p(c, '（2）待谱形稳定后保存，记录全能峰中心道址、总计数与半高宽。')
add_p(c, '（3）依次升高偏压至 50 V，每个偏压下重新采集并记录三项指标，采集结束后将偏压缓慢归零。')
add_p(c, '2.数据记录', 'sub')
add_p(c, '表2 全能峰指标随偏压变化记录表', 'caption')
add_table(c, ['偏压（V）', '0', '5', '10', '20', '30', '40', '50'],
          [['总计数', '4803', '4790', '4711', '4550', '4825', '4692', '4648'],
           ['中心道址', '152.48', '363.72', '535.01', '587.48', '592.51', '594', '595.51'],
           ['半高宽', '12.19', '11.26', '6.96', '5.35', '4.81', '5.48', '4.98']])

add_p(c, '实验三：充入空气改变气压', 'exp')
add_p(c, '1.实验步骤', 'sub')
add_p(c, '（1）偏压固定 50 V、源距 1 cm，记录真空附近 870 Pa 时的能谱作为基准。')
add_p(c, '（2）打开充气阀向测量室内缓慢充入空气，分别在 6300 Pa、33000 Pa 和大气压下采集能谱，记录三项指标。')
add_p(c, '2.数据记录', 'sub')
add_p(c, '表3 全能峰指标随气压变化记录表', 'caption')
add_table(c, ['气压', '870 Pa', '6300 Pa', '33000 Pa', '大气压'],
          [['总计数', '4643', '4678', '4624', '4626'],
           ['中心道址', '596.49', '546.04', '516.53', '466.24'],
           ['半高宽', '5.14', '19.36', '27.24', '40.06']])

add_p(c, '实验四：大气压下改变源距', 'exp')
add_p(c, '1.实验步骤', 'sub')
add_p(c, '（1）测量室保持大气压、偏压 50 V，源距置于 2 cm，采集能谱并记录指标。')
add_p(c, '（2）将源距增大到 7 cm，重新采集，观察计数与全能峰情况。')
add_p(c, '2.数据记录', 'sub')
add_p(c, '表4 全能峰指标随源距变化记录表（“—”表示无全能峰）', 'caption')
add_table(c, ['源距', '2 cm', '7 cm'],
          [['总计数', '2215', '0'],
           ['中心道址', '367.48', '—'],
           ['半高宽', '38.1', '—']])

add_p(c, '实验五：放置 Al 样品', 'exp')
add_p(c, '1.实验步骤', 'sub')
add_p(c, '（1）测量室抽真空至约 19 Pa，源距 7 cm、偏压 50 V，先测量无样品时的能谱作为基准。')
add_p(c, '（2）在源与探测器之间放置 5 μm Al 样品，采集能谱并记录指标，再更换为 10 μm Al 样品重复测量。')
add_p(c, '2.数据记录', 'sub')
add_p(c, '表5 不同厚度 Al 样品全能峰指标记录表', 'caption')
add_table(c, ['Al 样品', '无', '5 μm', '10 μm'],
          [['总计数', '1696', '1778', '1766'],
           ['中心道址', '598', '503.51', '391.92'],
           ['半高宽', '2.97', '19.47', '25.42'],
           ['分辨率（%）', '0.5', '3.87', '6.49']])

add_p(c, '实验六：HPGe 能量刻度与未知核素判别', 'exp')
add_p(c, '1.实验步骤', 'sub')
add_p(c, '（1）观察 HPGe 测量系统组成，确认液氮制冷与铅屏蔽室正常。')
add_p(c, '（2）分别采集 ¹³⁷Cs、⁶⁰Co 能谱，记录各全能峰能量与中心道址。')
add_p(c, '（3）以三个刻度点最小二乘拟合能量-道址关系，再采集未知源能谱，由中心道址推算能量并判断核素。')
add_p(c, '2.数据记录', 'sub')
add_p(c, '表6 HPGe 能量刻度与未知峰数据表', 'caption')
add_table(c, ['核素', '能量（keV）', '中心道址（道）'],
          [['¹³⁷Cs', '662', '1672'],
           ['⁶⁰Co', '1170', '2960'],
           ['⁶⁰Co', '1330', '3366'],
           ['未知核素', '约 834（推算）', '2108']])

add_p(c, '实验七：Si(Li) 探测器观察特征 X 射线', 'exp')
add_p(c, '1.实验步骤', 'sub')
add_p(c, '（1）Si(Li) 探测器加 −1000 V 高压，以 ²³⁸Pu 为激发源，分别放置 Cu、Pb 样品。')
add_p(c, '（2）用多道分析器采集特征 X 射线谱，结合壳层结合能判断各谱对应的线系。')
add_p(c, '2.数据记录', 'sub')
add_p(c, '表7 Cu、Pb 壳层结合能与观察到的特征 X 线系', 'caption')
add_table(c, ['元素', 'K 壳层结合能（keV）', 'L 壳层结合能（keV）', '观察到的线系'],
          [['Cu', '8.98', '0.93', 'K 系'],
           ['Pb', '88.0', '13～16', 'L 系']])

# ===== 5 数据分析及实验结果 =====
c = cells[4]
add_p(c, '实验一：脉冲信号幅度随偏压的变化', 'exp')
add_figure(c, 'fig1.png', '图1 α-PIPS 输出脉冲信号幅度随偏压的变化曲线')
add_p(c, '由图1可见，脉冲信号幅度随偏压升高先迅速增大、后趋于饱和。0 V 时信号幅度为 300 mV，5 V、10 V 分别升至 537 mV、712 mV，20 V 起稳定在 775 mV。偏压升高使耗尽层加厚、结区电场增强，电荷收集效率提高；当灵敏区厚度大于 α 在硅中的射程（20 V 后），α 能量全部沉积在耗尽层，信号不再增大。0 V 时仍有 300 mV 信号，源于 pn 结内建电场对零偏结区内载流子的分离与收集。')

add_p(c, '实验二：能谱随偏压的变化', 'exp')
add_figure(c, 'fig2.png', '图2 全能峰中心道址与半高宽随偏压的变化曲线')
add_figure(c, 'fig3.png', '图3 全能峰总计数随偏压的变化曲线')
add_p(c, '由图2可知，中心道址由 0 V 时的 152.48 道快速增大，20 V 时达 587.48 道，之后仅小幅增加、50 V 时为 595.51 道，说明电荷收集在 20 V 左右已基本完全；半高宽由 12.19 道减小，20 V 后稳定在约 5 道，峰形明显变尖锐。由图3可知，总计数在 4550～4825 之间无规则小幅波动，均值约 4689，没有随偏压变化的趋势，与“偏压只改变能量收集、不改变入射粒子数”的理论分析一致。综合判断，使道址和半高宽同时达到稳定的偏压约为 20～30 V，可作为该探测器的工作偏压。')

add_p(c, '实验三：充入空气改变气压', 'exp')
add_figure(c, 'fig4.png', '图4 全能峰中心道址与半高宽随气压的变化曲线')
add_p(c, '由图4及表3可知，总计数在 4624～4678 之间基本不变，因为 1 cm 源距小于 α 在各气压空气中的射程。中心道址由 870 Pa 时的 596.49 道单调下降至大气压下的 466.24 道，空气密度越大，α 在空气层中损失的能量越多，到达探测器的剩余能量越小。半高宽由 5.14 道急剧增大到 40.06 道，这是空气层能量歧离随厚度增大而加剧、并叠加空气散射的结果，表明测量 α 能谱时应尽量抽真空以保证能量分辨率。')

add_p(c, '实验四：大气压下改变源距', 'exp')
add_figure(c, 'fig5.png', '图5 大气压下源距对 α 测量结果的影响')
add_p(c, '由图5可知，源距 2 cm 时总计数为 2215、中心道址 367.48 道、半高宽 38.1 道；源距增大到 7 cm 时总计数为 0、无全能峰。一方面源距增大使探测器所张立体角减小、计数按平方反比下降；另一方面 α 在空气中路径加长、能量损失增大，7 cm 已达到 α 在空气中的射程，粒子在到达探测器前被全部吸收。')

add_p(c, '实验五：放置 Al 样品', 'exp')
add_figure(c, 'fig6.png', '图6 不同厚度 Al 样品全能峰指标变化曲线')
add_p(c, '由图6可知，中心道址由无样品的 598 道降至 5 μm 时的 503.51 道、10 μm 时的 391.92 道，Al 越厚 α 能量损失越大；半高宽由 2.97 道增大到 19.47、25.42 道，能量分辨率由 0.5% 变差到 3.87%、6.49%，体现 Al 内能量歧离对峰的展宽作用。总计数在 1696～1778 之间基本不变，真空几何条件下 α 能穿过薄 Al 箔。')
add_figure(c, 'fig9.png', '图7 ²⁴¹Am α 全能峰实测能谱（非标准高斯分布）')
add_p(c, '由图7可见，²⁴¹Am 的 α 全能峰并非标准高斯分布，而呈左侧平滑、右侧近似垂直的形状。结合原理可知，²⁴¹Am 发射的 5.486 MeV、5.443 MeV、5.388 MeV 三个能量分支的峰部分重叠，探测器分辨率不足以将其完全分开，低能分支叠加在主峰左侧形成平滑拖尾，主峰右侧因没有更高能量的事件而近似垂直下降。')

add_p(c, '实验六：HPGe 能量刻度与未知核素判别', 'exp')
add_figure(c, 'fig7.png', '图8 HPGe 能量刻度最小二乘拟合')
add_p(c, '由图8可知，三个刻度点几乎严格落在一条直线上，拟合关系为 E=0.3944·CH+2.66（keV），R²≈1.000，说明道址与能量线性关系极好。未知峰 2108 道对应能量约 834 keV，与 ⁵⁴Mn 衰变发射的 834.8 keV 特征 γ 射线相符，故未知核素为 ⁵⁴Mn。')

add_p(c, '实验七：Si(Li) 探测器观察特征 X 射线', 'exp')
add_figure(c, 'fig10.png', '图9 Cu、Pb 的特征 X 射线能谱')
add_p(c, '由图9可知，Cu 的能谱在 8.04 keV、8.91 keV 处出现 Kα、Kβ 峰，为 K 系特征 X 射线；Pb 的能谱在 10.55、12.61 keV 处出现 Lα、Lβ 峰，为 L 系特征 X 射线。')
add_figure(c, 'fig11.png', '图10 发生光电效应的壳层随入射光子能量的关系')
add_p(c, '由图10的吸收边关系可知，入射光子能量（13～20 keV）高于 Cu 的 K 壳层结合能（8.98 keV），可击出 Cu 的 K 层电子，故 Cu 显示 K 系；该能量低于 Pb 的 K 壳层结合能（88 keV），无法激发 K 层，但高于 Pb 的 L 壳层结合能（13～16 keV），故 Pb 显示 L 系。随入射光子能量依次越过 M、L、K 吸收边，可发生光电效应的壳层依次增多，特征 X 线系由入射光子能量与壳层结合能的相对大小决定。')

# ===== 6 思考题 =====
c = cells[5]
add_p(c, '（1）随着加在金硅面垒探测器上的偏压逐渐上升，能谱会有什么变化？为什么？如何设置合适的工作偏压？', 'sub')
add_p(c, '答：随偏压升高，耗尽层加厚、电荷收集趋于完全，全能峰中心道址先迅速增大后趋于稳定，半高宽先明显减小后保持在较小值，总计数基本不变。工作偏压应选择使全能峰道址和半高宽都已达到稳定、且留有一定余量的最小偏压附近。本实验中 20 V 后道址与信号幅度已基本饱和，可选 20～30 V 作为工作偏压，既保证电荷完全收集、分辨率最佳，又避免偏压过高导致漏电流和噪声增大。')
add_p(c, '（2）能否用金硅面垒探测器探测 γ 射线？为什么？', 'sub')
add_p(c, '答：一般不适合。金硅面垒灵敏区厚度通常只有几十到几百微米，γ 射线穿透能力强、在硅中的光电吸收截面小，绝大多数 γ 直接穿过薄灵敏区而不发生作用，探测效率极低；即使发生作用也多为康普顿散射，能量难以完全沉积。因此金硅面垒主要用于 α 等短射程重带电粒子，γ 测量通常采用灵敏体积大的 HPGe 或 CdZnTe 等探测器。')
add_p(c, '（3）高纯锗探测器测量 ¹³⁷Cs、⁶⁰Co 源时，各个全能峰的能量分辨率是否一致？为什么？', 'sub')
add_p(c, '答：不一致，通常能量越高相对分辨率越小（越好）。能量分辨率主要由载流子数统计涨落、电荷收集和电子学噪声决定，统计项近似与 √E 成正比，故相对半高宽 FWHM/E 近似随 E 增大而减小；但绝对半高宽（keV）随能量增大而增大。因此 1.17 MeV、1.33 MeV 峰的相对分辨率优于 662 keV 峰。')
add_p(c, '（4）X-PIPS 探测器为什么只能测量低能 X/γ 射线？', 'sub')
add_p(c, '答：X-PIPS 灵敏区厚度小、入射窗薄，适合低能射线进入并在灵敏区内被完全吸收；高能 X/γ 穿透能力强，薄灵敏区无法有效阻止，作用概率和能量完全沉积比例都很低，探测效率差。其设计针对数 keV 到约 30 keV 的低能 X 射线和光子，高能射线应采用 HPGe 等灵敏体积更大的探测器。')

# ===== 7 实验成果分析及建议 =====
c = cells[6]
add_p(c, '1.实验成果', 'sub')
add_p(c, '（1）测得 α-PIPS 脉冲幅度随偏压变化曲线，验证了耗尽层厚度随偏压增大、信号在 20 V 后饱和的规律，并解释了零偏压下仍有信号源于 pn 结内建电场。')
add_p(c, '（2）测得能谱随偏压变化：中心道址增大后稳定、总计数基本不变、半高宽减小，确定合适工作偏压约 20～30 V。')
add_p(c, '（3）测得气压、源距、Al 箔厚度对全能峰的影响，验证了空气层能量损失与能量歧离、α 射程及平方反比立体角效应，7 cm 空气中 α 被全部吸收。')
add_p(c, '（4）完成 HPGe 三点能量刻度（E=0.3944·CH+2.66，R²≈1），由 2108 道推算未知能量约 834 keV，判断核素为 ⁵⁴Mn。')
add_p(c, '（5）分析 Cu、Pb 特征 X 射线谱，结合壳层结合能解释了 Cu 显示 K 系、Pb 显示 L 系的原因。')
add_p(c, '2.改进建议', 'sub')
add_p(c, '（1）α 测量前充分抽真空并检查气密性，减少空气能量损失和能量歧离对峰位、分辨率的影响。')
add_p(c, '（2）调节偏压时缓慢升压，以道址和半高宽同时稳定作为工作偏压判据，避免偏压超过规定上限。')
add_p(c, '（3）充放气和改变源距时缓慢操作并固定几何位置，适当增加重复测量以减小统计涨落。')
add_p(c, '（4）HPGe 需保证液氮冷却、铅屏蔽室正常工作，刻度点应覆盖待测能量范围以减小刻度误差。')

doc.save(TARGET)
print('saved:', TARGET)
