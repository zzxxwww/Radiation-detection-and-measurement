# -*- coding: utf-8 -*-
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size'] = 11
plt.rcParams['axes.edgecolor'] = '#404040'
plt.rcParams['grid.color'] = '#BFBFBF'
plt.rcParams['grid.linestyle'] = '--'
plt.rcParams['grid.linewidth'] = 0.7

BLUE = '#1f4e79'
ORANGE = '#c55a11'
GREEN = '#548235'
GRAY = '#7f7f7f'
RED = '#a6212c'

out = r"D:\learn\辐射探测与测量课程资料\实验课\2-4半导体探测器的认识\_工作缓存\figures"
os.makedirs(out, exist_ok=True)

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(out, name), dpi=200, bbox_inches='tight')
    plt.close(fig)
    print(name)

# ---------- 数据 ----------
v = [0, 5, 10, 20, 30, 40, 50]
amp = [300, 537, 712, 775, 775, 775, 775]
tot = [4803, 4790, 4711, 4550, 4825, 4692, 4648]
ch = [152.48, 363.72, 535.01, 587.48, 592.51, 594, 595.51]
fwhm = [12.19, 11.26, 6.96, 5.35, 4.81, 5.48, 4.98]

# 图1 脉冲幅度-偏压
fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.plot(v, amp, '-o', color=BLUE, lw=1.8, ms=6, mfc='white', mec=BLUE)
ax.set_xlabel('偏压 / V')
ax.set_ylabel('脉冲信号幅度 / mV')
ax.set_title('α-PIPS 输出脉冲信号幅度随偏压的变化')
ax.grid(True, alpha=0.7)
ax.set_xticks(v)
save(fig, 'fig1.png')

# 图2 中心道址/FWHM-偏压 双轴
fig, ax1 = plt.subplots(figsize=(6.6, 4.3))
l1, = ax1.plot(v, ch, '-o', color=BLUE, lw=1.8, ms=6, mfc='white', mec=BLUE, label='中心道址')
ax1.set_xlabel('偏压 / V')
ax1.set_ylabel('中心道址 / 道', color=BLUE)
ax1.tick_params(axis='y', labelcolor=BLUE)
ax1.set_xticks(v)
ax1.grid(True, alpha=0.7)
ax2 = ax1.twinx()
l2, = ax2.plot(v, fwhm, '-s', color=ORANGE, lw=1.8, ms=6, mfc='white', mec=ORANGE, label='半高宽')
ax2.set_ylabel('半高宽 / 道', color=ORANGE)
ax2.tick_params(axis='y', labelcolor=ORANGE)
ax1.legend(handles=[l1, l2], loc='center right', framealpha=0.9)
ax1.set_title('全能峰中心道址与半高宽随偏压的变化')
save(fig, 'fig2.png')

# 图3 总计数-偏压
fig, ax = plt.subplots(figsize=(6.4, 4.0))
ax.plot(v, tot, '-o', color=GREEN, lw=1.8, ms=6, mfc='white', mec=GREEN)
ax.axhline(np.mean(tot), color=GRAY, ls=':', lw=1.4, label='均值 %.0f' % np.mean(tot))
ax.set_xlabel('偏压 / V')
ax.set_ylabel('总计数')
ax.set_title('全能峰总计数随偏压的变化')
ax.set_ylim(4300, 5000)
ax.set_xticks(v)
ax.grid(True, alpha=0.7)
ax.legend()
save(fig, 'fig3.png')

# 图4 气压 双轴（对数x）
p = [870, 6300, 33000, 101325]
plabels = ['870', '6300', '33000', '大气压\n(101325)']
tot3 = [4643, 4678, 4624, 4626]
ch3 = [596.49, 546.04, 516.53, 466.24]
fwhm3 = [5.14, 19.36, 27.24, 40.06]
fig, ax1 = plt.subplots(figsize=(6.8, 4.4))
x = np.arange(len(p))
l1, = ax1.plot(x, ch3, '-o', color=BLUE, lw=1.8, ms=7, mfc='white', mec=BLUE, label='中心道址')
ax1.set_ylabel('中心道址 / 道', color=BLUE)
ax1.tick_params(axis='y', labelcolor=BLUE)
ax1.set_xticks(x)
ax1.set_xticklabels(plabels)
ax1.set_xlabel('测量室内气压 / Pa')
ax1.grid(True, alpha=0.7)
ax2 = ax1.twinx()
l2, = ax2.plot(x, fwhm3, '-s', color=ORANGE, lw=1.8, ms=7, mfc='white', mec=ORANGE, label='半高宽')
ax2.set_ylabel('半高宽 / 道', color=ORANGE)
ax2.tick_params(axis='y', labelcolor=ORANGE)
ax1.legend(handles=[l1, l2], loc='lower left', framealpha=0.9)
ax1.set_title('全能峰中心道址与半高宽随气压的变化')
save(fig, 'fig4.png')

# 图5 距离
fig, axs = plt.subplots(1, 2, figsize=(7.6, 3.8))
d = ['2 cm', '7 cm']
axs[0].bar(d, [2215, 0], color=[BLUE, GRAY], width=0.55, edgecolor='white')
for i, val in enumerate([2215, 0]):
    axs[0].text(i, val + 40, str(val), ha='center', fontsize=11)
axs[0].set_ylabel('总计数')
axs[0].set_title('总计数随源距的变化')
axs[0].set_ylim(0, 2500)
axs[0].grid(True, axis='y', alpha=0.7)
axs[1].bar(d, [367.48, 0], color=[GREEN, GRAY], width=0.55, edgecolor='white')
axs[1].text(0, 367.48 + 8, '367.48', ha='center', fontsize=11)
axs[1].text(1, 8, '无全能峰', ha='center', fontsize=10, color=RED)
axs[1].set_ylabel('中心道址 / 道')
axs[1].set_title('全能峰中心道址随源距的变化')
axs[1].set_ylim(0, 420)
axs[1].grid(True, axis='y', alpha=0.7)
fig.suptitle('大气压下源距对 α 测量结果的影响')
save(fig, 'fig5.png')

# 图6 Al 样品
s = ['无', '5 μm Al', '10 μm Al']
ch5 = [598, 503.51, 391.92]
fwhm5 = [2.97, 19.47, 25.42]
res5 = [0.5, 3.87, 6.49]
x = np.arange(len(s))
fig, ax1 = plt.subplots(figsize=(7.0, 4.3))
wbar = 0.34
b1 = ax1.bar(x - wbar/2, ch5, width=wbar, color=BLUE, label='中心道址', edgecolor='white')
ax1.set_ylabel('中心道址 / 道', color=BLUE)
ax1.tick_params(axis='y', labelcolor=BLUE)
ax1.set_xticks(x)
ax1.set_xticklabels(s)
ax1.set_ylim(0, 700)
ax1.grid(True, axis='y', alpha=0.7)
for rect, val in zip(b1, ch5):
    ax1.text(rect.get_x() + rect.get_width()/2, val + 10, '%.1f' % val, ha='center', fontsize=9.5)
ax2 = ax1.twinx()
b2 = ax2.bar(x + wbar/2, res5, width=wbar, color=ORANGE, label='能量分辨率', edgecolor='white')
ax2.set_ylabel('能量分辨率 / %', color=ORANGE)
ax2.tick_params(axis='y', labelcolor=ORANGE)
ax2.set_ylim(0, 8)
for rect, val in zip(b2, res5):
    ax2.text(rect.get_x() + rect.get_width()/2, val + 0.12, '%.2f' % val, ha='center', fontsize=9.5)
h1, l1 = ax1.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax1.legend(h1 + h2, l1 + l2, loc='upper right', framealpha=0.9)
ax1.set_title('不同厚度 Al 样品对全能峰的影响')
save(fig, 'fig6.png')

# 图7 HPGe 能量刻度
chs = np.array([1672.0, 2960.0, 3366.0])
es = np.array([662.0, 1170.0, 1330.0])
a, b = np.polyfit(chs, es, 1)
xx = np.linspace(1400, 3500, 100)
unk = 2108
eu = a*unk + b
fig, ax = plt.subplots(figsize=(6.8, 4.4))
ax.plot(xx, a*xx + b, '-', color=GRAY, lw=1.6, label='拟合 E = %.4f·CH + %.3f' % (a, b))
ax.scatter(chs, es, color=BLUE, s=55, zorder=5, label='刻度点')
for cx, cy in zip(chs, es):
    ax.annotate('(%d, %g)' % (cx, cy), (cx, cy), textcoords='offset points', xytext=(8, -4), fontsize=9.5)
ax.scatter([unk], [eu], color=RED, s=65, marker='^', zorder=6, label='未知峰 (2108, %.1f)' % eu)
ax.annotate('未知核素 2108 道\nE ≈ %.1f keV' % eu, (unk, eu), textcoords='offset points', xytext=(-10, 28),
            fontsize=10, color=RED, ha='center',
            arrowprops=dict(arrowstyle='->', color=RED, lw=1.2))
ax.set_xlabel('中心道址 / 道')
ax.set_ylabel('能量 / keV')
ax.set_title('HPGe 探测器能量刻度（最小二乘线性拟合）')
ax.grid(True, alpha=0.7)
ax.legend(loc='upper left', framealpha=0.9)
save(fig, 'fig7.png')

# 图8 Cu/Pb 壳层结合能与入射能量范围
fig, ax = plt.subplots(figsize=(7.2, 4.2))
items = ['Cu K 壳层', 'Cu L 壳层', 'Pb L 壳层', 'Pb K 壳层']
be = [8.98, 0.93, 15.2, 88.0]
colors = [BLUE, GREEN, ORANGE, RED]
x = np.arange(len(items))
bars = ax.bar(x, be, color=colors, width=0.6, edgecolor='white')
for rect, val in zip(bars, be):
    ax.text(rect.get_x() + rect.get_width()/2, val + 1.2, '%.2f' % val, ha='center', fontsize=10)
ax.axhspan(13, 20, color='#ffd966', alpha=0.45, zorder=0)
ax.text(3.45, 16.5, '入射光子\n13~20 keV', ha='right', va='center', fontsize=10, color='#7f6000')
ax.set_xticks(x)
ax.set_xticklabels(items)
ax.set_ylabel('壳层结合能 / keV')
ax.set_ylim(0, 96)
ax.set_title('Cu、Pb 壳层结合能与 Pu-238 入射光子能量范围对比')
ax.grid(True, axis='y', alpha=0.7)
save(fig, 'fig8.png')

print('all figures done')
