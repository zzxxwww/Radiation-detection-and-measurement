# -*- coding: utf-8 -*-
import numpy as np

chs = np.array([1672.0, 2960.0, 3366.0])
es = np.array([662.0, 1170.0, 1330.0])

a, b = np.polyfit(chs, es, 1)
print('最小二乘线性拟合 E = a*CH + b')
print('a = %.6f keV/道' % a)
print('b = %.6f keV' % b)
for ch, e in zip(chs, es):
    pred = a*ch + b
    print('刻度点 CH=%d  标称=%g  拟合=%.3f  残差=%.3f' % (ch, e, pred, pred-e))
unknown = 2108
eu = a*unknown + b
print('未知核素 CH=%d  E=%.3f keV' % (unknown, eu))

# R^2
pred = a*chs + b
ss_res = np.sum((es-pred)**2)
ss_tot = np.sum((es-es.mean())**2)
print('R^2 = %.6f' % (1-ss_res/ss_tot))

# 分辨率相关：实验五 分辨率 = FWHM/峰能量对应道址? 数据直接给出
# 实验二 0V 道址152.48 对应能量（仅作收集不完全参考，不刻度）
