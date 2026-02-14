import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(dpi=150)  # 创建一个figure
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

index = np.arange(12)
x = [50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160]
y_total_ecc_80_128 = [14.89, 15.44, 18.13, 19.62, 22.08, 25.09, 27.37, 29.82, 32.96, 34.50, 37.18, 39.96]
y_total_ecc_80_256 = [27.99, 19.13, 24.98, 24.25, 32.35, 35.10, 38.74, 42.63, 47.12, 51.24, 51.01, 51.99]
y_total_cpabe_80_128 = [19.13, 18.26, 15.01, 17.38, 14.88, 14.50, 14.76, 14.26, 14.38, 14.25, 15.00, 14.38]
y_total_cpabe_80_256 = [41.88, 39.01, 38.00, 37.51, 37.26, 38.51, 38.51, 37.13, 38.01, 38.50, 39.00, 38.38]
width = 0.2
plt.bar(index - 1.5 * width, y_total_cpabe_80_128, width=width, label='Our scheme 80 128', fc='orange')
plt.bar(index - 0.5 * width, y_total_cpabe_80_256, width=width, label='Our scheme 80 256', fc='peru')
plt.bar(index + 0.5 * width, y_total_ecc_80_128, width=width, label='Lv et al. 80 128', fc='mediumseagreen', tick_label=x)
plt.bar(index + 1.5 * width, y_total_ecc_80_256, width=width, label='Lv et al. 80 256', fc='dodgerblue')

ax.set_xlabel("Number of blockchain nodes", size=11)
ax.set_ylabel("Total time (ms)", size=11)
plt.ylim(ymax=80)
plt.legend(loc='upper left')
plt.savefig("local_en", dpi=150)
plt.show()
