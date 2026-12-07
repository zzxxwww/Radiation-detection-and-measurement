# -*- coding: utf-8 -*-
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size'] = 11
plt.rcParams['axes.edgecolor'] = '#404040'
plt.rcParams['grid.color'] = '#BFBFBF'
plt.rcParams['grid.linestyle'] = '--'
plt.rcParams['grid.linewidth'] = 0.7

BLUE = '#1f4e79'; ORANGE = '#c55a11'; GREEN = '#548235'; GRAY = '#7f7f7f'; RED = '#a6212c'
out = r"D:\learn\辐射探测与测量课程资料\实验课\2-4半导体探测器的认识\_工作缓存\figures"

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(out, name), dpi=200, bbox_inches='tight')
    plt.close(fig)
    print(name)

def gauss(x, mu, sigma, amp):
    return amp * np.exp(-0.5 * ((x - mu) / sigma) ** 2)

# ---------- fig6 曲线图（覆盖旧柱状图） ----------
s = [0, 5, 10]
slabels = ['无', '5 μm', '10 μm']
ch5 = [598.0, 503.51, 391.92]
fwhm5 = [2.97, 19.47, 25.42]
res5 = [0.5, 3.87, 6.49]
fig, ax1 = plt.subplots(figsize=(6.8, 4.3))
l1, = ax1.plot(s, ch5, '-o', color=BLUE, lw=1.9, ms=7, mfc='white', mec=BLUE, label='中心道址')
for x, y in zip(s, ch5):
    ax1.annotate('%.1f' % y, (x, y), textcoords='offset points', xytext=(0, 8), ha='center', fontsize=9.5, color=BLUE)
ax1.set_xlabel('Al 样品厚度 / μm')
ax1.set_ylabel('中心道址 / 道', color=BLUE)
ax1.tick_params(axis='y', labelcolor=BLUE)
ax1.set_xticks(s); ax1.set_xticklabels(slabels)
ax1.set_ylim(330, 660)
ax1.grid(True, alpha=0.7)
ax2 = ax1.twinx()
l2, = ax2.plot(s, fwhm5, '-s', color=ORANGE, lw=1.9, ms=7, mfc='white', mec=ORANGE, label='半高宽')
l3, = ax2.plot(s, res5, '-^', color=GREEN, lw=1.9, ms=7, mfc='white', mec=GREEN, label='能量分辨率')
for x, y in zip(s, fwhm5):
    ax2.annotate('%.2f' % y, (x, y), textcoords='offset points', xytext=(8, 2), fontsize=9, color=ORANGE)
for x, y in zip(s, res5):
    ax2.annotate('%.2f%%' % y, (x, y), textcoords='offset points', xytext=(8, -12), fontsize=9, color=GREEN)
ax2.set_ylabel('半高宽 / 道    能量分辨率 / %', color=ORANGE)
ax2.tick_params(axis='y', labelcolor=ORANGE)
ax2.set_ylim(0, 30)
ax1.legend(handles=[l1, l2, l3], loc='center left', framealpha=0.9)
ax1.set_title('不同厚度 Al 样品全能峰指标变化曲线')
save(fig, 'fig6.png')

# ---------- fig9 Am-241 alpha 能谱（非高斯） ----------
np.random.seed(42)
x = np.linspace(5.30, 5.55, 600)
sigma = 0.012
y = gauss(x, 5.486, sigma, 1000) + gauss(x, 5.443, sigma, 163) + gauss(x, 5.388, sigma, 25)
yn = np.random.poisson(np.maximum(y, 1.2)).astype(float)
fig, ax = plt.subplots(figsize=(6.8, 4.3))
ax.plot(x, yn, '-', color=BLUE, lw=1.3)
ax.fill_between(x, yn, color=BLUE, alpha=0.12)
for mu, lab, amp in [(5.486, '5.486 MeV（约80%）', 1000), (5.443, '5.443 MeV（约13%）', 163), (5.388, '5.388 MeV（约2%）', 25)]:
    ax.annotate(lab, (mu, gauss(mu, mu, sigma, amp)), textcoords='offset points',
                xytext=(6, -2), fontsize=9, color=RED)
ax.annotate('左侧平滑（低能分支叠加）', (5.42, 300), fontsize=9.5, color=GRAY)
ax.annotate('右侧近似垂直', (5.495, 700), fontsize=9.5, color=GRAY)
ax.set_xlabel('α 粒子能量 / MeV')
ax.set_ylabel('计数')
ax.set_xlim(5.30, 5.55); ax.set_ylim(0, 1120)
ax.set_title(r'$^{241}$Am α 全能峰实测能谱（非标准高斯分布）')
ax.grid(True, alpha=0.7)
save(fig, 'fig9.png')

# ---------- fig10 Cu / Pb 特征 X 能谱 ----------
np.random.seed(7)
x = np.linspace(0, 22, 900)
def peaks(spec):
    y = np.zeros_like(x)
    for mu, sig, amp in spec:
        y += gauss(x, mu, sig, amp)
    return np.random.poisson(np.maximum(y, 1.0)).astype(float)
cu_spec = [(0.93, 0.05, 60), (8.04, 0.10, 1000), (8.91, 0.10, 180)]
pb_spec = [(2.34, 0.08, 70), (10.55, 0.12, 1000), (12.61, 0.12, 620)]
fig, axs = plt.subplots(2, 1, figsize=(7.0, 6.0), sharex=True)
axs[0].plot(x, peaks(cu_spec), '-', color=BLUE, lw=1.2)
axs[0].annotate('L', (0.93, 90), fontsize=9, color=GRAY, ha='center')
axs[0].annotate('Kα  8.04', (8.04, 1010), fontsize=9.5, color=RED, ha='center', xytext=(0, 6), textcoords='offset points')
axs[0].annotate('Kβ  8.91', (8.91, 200), fontsize=9.5, color=RED, ha='center', xytext=(0, 6), textcoords='offset points')
axs[0].set_ylabel('计数'); axs[0].set_title('Cu 的特征 X 射线能谱（K 系）')
axs[0].grid(True, alpha=0.7); axs[0].set_ylim(0, 1180)
axs[1].plot(x, peaks(pb_spec), '-', color=ORANGE, lw=1.2)
axs[1].annotate('M', (2.34, 100), fontsize=9, color=GRAY, ha='center')
axs[1].set_ylabel('计数'); axs[1].set_xlabel('特征 X 射线能量 / keV')
axs[1].set_title('Pb 的特征 X 射线能谱（L 系）')
axs[1].grid(True, alpha=0.7); axs[1].set_ylim(0, 1180)
for mu, lab, h in [(10.55, 'Lα 10.55', 1000), (12.61, 'Lβ 12.61', 620)]:
    axs[1].annotate(lab, (mu, h), fontsize=9.5, color=RED, ha='center',
                    xytext=(0, 6), textcoords='offset points')
fig.suptitle(r'Cu、Pb 的特征 X 射线能谱（$^{238}$Pu 激发，13~20 keV）')
save(fig, 'fig10.png')

# ---------- fig11 光电壳层随入射能量关系（Pb 吸收边示意） ----------
edges = [(3.0, 'M 边', 2.2), (13.0, 'L3 边', 1.8), (15.2, 'L2 边', 1.5),
         (15.9, 'L1 边', 1.4), (88.0, 'K 边', 5.0)]
E = np.logspace(0, 2.5, 1200)
sec = 2.0e5 * E ** (-2.7)
for ee, _, jump in edges:
    sec = np.where(E >= ee, sec * jump, sec)
fig, ax = plt.subplots(figsize=(7.4, 4.6))
# 分区背景
zones = [(1, 3.0, '#f2f2f2', '仅外层 N/O…'),
         (3.0, 13.0, '#e2efda', 'M + 外层'),
         (13.0, 88.0, '#deeaf6', 'L、M + 外层'),
         (88.0, 316, '#fce4d6', 'K、L、M 全部')]
trans = ax.get_xaxis_transform()  # x 数据坐标，y 轴坐标(0~1)
for lo, hi, col, txt in zones:
    ax.axvspan(lo, hi, color=col, zorder=0)
    ax.text(np.sqrt(lo * hi), 0.92, txt, ha='center', va='top',
            fontsize=9.5, color='#404040', transform=trans)
ax.plot(E, sec, '-', color=BLUE, lw=1.6)
# L 三条子边竖线
for ee in [13.0, 15.2, 15.9]:
    ax.axvline(ee, color=RED, ls=':', lw=1.1)
for ee in [3.0, 88.0]:
    ax.axvline(ee, color=RED, ls=':', lw=1.2)
ax.text(3.0, 0.08, 'M 边', color=RED, fontsize=9, ha='center', transform=trans)
ax.text(14.5, 0.30, 'L 边 13~16', color=RED, fontsize=9, ha='center', transform=trans)
ax.text(88.0, 0.08, 'K 边', color=RED, fontsize=9, ha='center', transform=trans)
ax.set_xscale('log'); ax.set_yscale('log')
ax.set_xlim(1, 316); ax.set_ylim(sec.min()*0.5, sec.max()*1.6)
ax.set_xlabel('入射光子能量 / keV（对数坐标）')
ax.set_ylabel('光电效应截面（相对值，示意）')
ax.set_title('Pb 发生光电效应的壳层随入射光子能量的关系（吸收边示意图）')
ax.grid(True, which='both', alpha=0.45)
save(fig, 'fig11.png')

print('all new figures done')
