# -*- coding: utf-8 -*-
import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = r"D:\learn\辐射探测与测量课程资料\实验课\2-4半导体探测器的认识"
TARGET = os.path.join(BASE, "课堂笔记.docx")

doc = Document()
sec = doc.sections[0]
sec.page_width = Inches(8.27); sec.page_height = Inches(11.69)
sec.top_margin = Inches(0.98); sec.bottom_margin = Inches(0.98)
sec.left_margin = Inches(1.0); sec.right_margin = Inches(1.0)

def style_run(run, size=11, bold=False, east='宋体', west='Times New Roman', color=(0, 0, 0)):
    run.font.name = west
    run._element.rPr.rFonts.set(qn('w:eastAsia'), east)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(*color)

def title(text):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(10)
    style_run(p.add_run(text), size=16, bold=True, east='黑体')

def h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4)
    style_run(p.add_run(text), size=13, bold=True, east='黑体')

def h2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(2)
    style_run(p.add_run(text), size=11, bold=True, east='黑体')

def item(text, bold_lead=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.4
    if bold_lead:
        style_run(p.add_run(bold_lead), bold=True)
    style_run(p.add_run(text))

def shade(cell, color='D9D9D9'):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear'); shd.set(qn('w:fill'), color)
    tcPr.append(shd)

def no_indent(cell):
    pPr = cell.paragraphs[0]._p.get_or_add_pPr()
    ind = pPr.find(qn('w:ind'))
    if ind is None:
        ind = OxmlElement('w:ind'); pPr.append(ind)
    ind.set(qn('w:firstLine'), '0'); ind.set(qn('w:firstLineChars'), '0')

def make_table(header, rows, sizes=None):
    t = doc.add_table(rows=len(rows)+1, cols=len(header))
    t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for j, h in enumerate(header):
        c = t.rows[0].cells[j]; c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER; no_indent(c)
        style_run(c.paragraphs[0].add_run(h), size=10, bold=True, east='黑体')
        shade(c)
    for i, row in enumerate(rows, start=1):
        trPr = t.rows[i]._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))
        for j, val in enumerate(row):
            c = t.rows[i].cells[j]; c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER if j == 0 else WD_ALIGN_PARAGRAPH.LEFT
            no_indent(c)
            style_run(c.paragraphs[0].add_run(val), size=9.5)
    trPr0 = t.rows[0]._tr.get_or_add_trPr(); trPr0.append(OxmlElement('w:tblHeader'))
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

# ================= 内容 =================
title('半导体探测器的认识 · 课堂笔记')

h1('一、基本原理')
item('反向偏置的 pn 结二极管，用硅、锗等半导体替代气体，本质是“固体电离室”。', '1. 本质：')
item('pn 结耗尽层即灵敏区；反向偏压升高 → 耗尽层加厚、结区电场增强。', '2. 灵敏区：')
item('射线入射产生电子-空穴对，在电场中漂移、被电极收集，形成感生电荷脉冲。', '3. 过程：')
item('硅 3.60 eV、锗 2.95 eV（气体约 30 eV）；载流子数多、统计涨落小，故能量分辨率高。', '4. 平均电离能：')
item('完全收集时，脉冲幅度正比于粒子在耗尽区中沉积的能量。', '5. 幅度关系：')
item('零偏压下 pn 结内建电场仍存在、有一定结区，故偏压为 0 仍有信号（幅度最小）。', '6. 零偏信号：')
item('灵敏区厚度大于粒子射程后，能量全部沉积，信号不再增加（饱和）。', '7. 饱和条件：')

h1('二、常见类型与适用射线')
make_table(['探测器', '主要特点', '测量对象'],
           [['金硅面垒', '结构简单，怕光（见光不能用）', 'α 等短射程重带电粒子'],
            ['α-PIPS', '钝化离子注入工艺，分辨率优于金硅面垒', 'α 粒子'],
            ['HPGe（同轴）', '液氮冷却、铅屏蔽，分辨率极好', 'γ 能谱（最高约 10 MeV）'],
            ['HPGe（平面型）', '灵敏区较薄', '中高能带电粒子、300~600 keV X/γ'],
            ['Si(Li)', '低温保存与使用', '低能 X 射线、低能 γ'],
            ['X-PIPS', '薄窗、薄灵敏区', '数 keV~30 keV 低能 X/γ'],
            ['SDD', '硅漂移探测器，计数率高', '低能 X 射线'],
            ['CdZnTe', '化合物半导体，室温工作', '室温 γ 测量'],
            ['其他', 'CdTe、HgI₂、CVD 金刚石、雪崩二极管', '特种测量']])

h1('三、性能指标')
item('R = FWHM/E ×100%，数值越小分辨率越好。', '能量分辨率：')
make_table(['探测器（射线）', '能量分辨率'],
           [['HPGe（¹³⁷Cs 662 keV γ）', '约 0.3%（千分之三）'],
            ['CdZnTe（γ）', '1.49%'],
            ['金硅面垒（5.486 MeV α）', '1.3% 以上'],
            ['α-PIPS（5.486 MeV α）', '约 0.9%']])
item('下限由入射窗材料与厚度决定，上限由灵敏体积厚度决定。', 'HPGe 能量范围：')
item('能量越高，相对分辨率越好（统计项近似 ∝√E）；但绝对半高宽（keV）随能量增大。', '规律：')

h1('四、实验内容与结论（7 个实验）')
h2('共同条件：²⁴¹Am α 源（全能峰 5.486 MeV），源距 1 cm，真空约 19 Pa，避光。')
item('幅度随偏压先升后饱和：0 V→300 mV，20 V 后稳定 775 mV；0 V 有信号源于内建电场。', '实验1 ')
item('道址由 152 升至约 590 后稳定；总计数基本不变（均值约 4689）；半高宽 12.2→约 5。工作偏压选 20~30 V。', '实验2 ')
item('总计数不变（1 cm 在 α 射程内）；道址 596→466 左移；半高宽 5.1→40.1（能量歧离随空气层加厚而增大）。', '实验3 ')
item('2 cm 计数 2215、道址 367；7 cm 超过 α 射程被全部吸收，计数为 0、无峰。计数随立体角近似平方反比下降。', '实验4 ')
item('真空 7 cm：计数基本不变，道址 598→392，半高宽 2.97→25.4，分辨率 0.5%→6.49%。²⁴¹Am 三分支 5.486(80%)、5.44(13%)、5.38(2%) 分辨率不足无法分开，故峰形左平滑、右陡直，非标准高斯。', '实验5 ')
item('三点最小二乘刻度 E=0.3944·CH+2.66（R²≈1）；未知峰 2108 道 → 约 834 keV，对应 ⁵⁴Mn（834.8 keV γ）。', '实验6 ')
item('−1000 V，²³⁸Pu 激发（13~20 keV）：Cu K 结合能 8.98 keV 小于入射能，显示 K 系；Pb K 结合能 88 keV 大于入射能、L 结合能 13~16 keV 在范围内，显示 L 系。', '实验7 ')

h1('五、关键公式')
item('N = E/ω（ω 为产生一个电子-空穴对的平均能量）', '载流子数：')
item('E = a·CH + b（能量刻度）', '刻度关系：')
item('R = FWHM/E ×100%', '分辨率：')

h1('六、思考题速答')
item('道址先升后稳、半高宽先减后稳、总计数不变；选道址与半高宽同时稳定的最小偏压（本实验 20~30 V），兼顾分辨率与低噪声。', '1. 偏压影响及选择：')
item('不适合。灵敏区薄、γ 在硅中作用截面小，绝大多数 γ 直接穿过，效率极低；γ 测量用 HPGe、CdZnTe。', '2. 金硅面垒能否测 γ：')
item('不一致。统计涨落项近似 ∝√E，能量越高相对分辨率越好，故 ⁶⁰Co 峰优于 ¹³⁷Cs 峰。', '3. 各全能峰分辨率：')
item('灵敏区薄、窗薄，低能射线可完全吸收；高能射线穿透薄灵敏区，作用与沉积比例低、效率差。', '4. X-PIPS 为何只测低能：')

h1('七、安全与注意事项')
item('探测器轻拿轻放，严禁触摸探头表面。')
item('演示性实验，不擅自动放射源及射线装置。')
item('观察 HPGe 注意液氮安全与铅屏蔽室使用，停留在老师指定的安全区域。')

doc.save(TARGET)
print('saved:', TARGET)
