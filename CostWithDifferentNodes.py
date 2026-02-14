import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

fig, ax = plt.subplots(dpi=150)  # 创建一个figure

x = [20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120]
plt.xticks(size=12)
plt.yticks(size=12)
y_ecc = [9.67, 10.92, 15.00, 18.44, 22.90, 26.38, 30.10, 32.90, 36.35, 40.38, 45.48]
ax.plot(x, y_ecc, color='b', linestyle='-', marker='o', label="Lv et al.")
y_cpabe = [28.25, 26.54, 27.48, 28.79, 26.54, 29.10, 27.29, 29.08, 28.50, 28.08, 28.13]
ax.plot(x, y_cpabe, color='r', linestyle='-', marker='o', label="Our scheme")

ax.xaxis.set_major_locator(ticker.MultipleLocator(10))
ax.legend(loc='upper left', prop={"size": 10})
ax.set_xlabel('Number of blockchain nodes', size=13)
ax.set_ylabel('Total time (ms)', size=13)
ax.grid(True, linestyle="--", alpha=0.5)
plt.xlim(xmin=10, xmax=130)
plt.ylim(ymin=0, ymax=70)
plt.savefig("CostWithDifferentNodes_en", dpi=150)
plt.show()
