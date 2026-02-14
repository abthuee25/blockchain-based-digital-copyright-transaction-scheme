import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# 现在密码学实现基本只使用Type A和Type A1的。前者为对称质数阶双线性群，后者为合数阶对称双线性群
# 通过JPBC代码生成参数的说明: https://blog.csdn.net/liuweiran900217/article/details/45080653?spm=1001.2014.3001.5501
# Type A曲线需要两个参数：rBit是Zp# 中阶数p# 的比特长度；qBit是G# 中阶数的比特长度。
# Type A1曲线需要二个参数：numPrime是阶数N中有几个质数因子；qBit是每个质数因子的比特长度。
# Type A1的效率较Type A低但利用子群的正交性可以实现更复杂的功能

plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

fig, ax = plt.subplots(dpi=150)  # 创建一个figure

x = [20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120]
plt.xticks(size=12)
plt.yticks(size=12)
y_A_80_128 = [10.13, 9.38, 8.88, 9.88, 8.38, 8.63, 8.75, 8.63, 8.75, 9.13, 8.63]
y_A_80_256 = [30.88, 29.00, 28.38, 27.75, 27.88, 28.00, 28.38, 28.25, 28.38, 28.25, 28.38]
y_A_80_512 = [125.38, 124.38, 124.13, 123.38, 125.50, 125.88, 126.50, 125.25, 126.75, 126.63, 126.88]
y_A_160_128 = [21.13, 19.13, 18.50, 18.50, 19.00, 18.38, 18.50, 18.88, 18.50, 18.75, 20.88]
y_A_160_256 = [42.63, 37.88, 37.50, 37.50, 38.00, 37.75, 38.88, 37.63, 37.75, 37.75, 38.25]
y_A_160_512 = [141.88, 138.75, 139.38, 138.75, 140.00, 140.50, 141.88, 139.38, 140.88, 139.50, 141.38]

ax.plot(x, y_A_80_128, color='c', linestyle='-', marker='o', label="Zp阶数p 80bit, G阶数q 128bit")
ax.plot(x, y_A_80_256, color='darkorange', linestyle='-', marker='s', label="Zp阶数p 80bit, G阶数q 256bit")
ax.plot(x, y_A_80_512, color='g', linestyle='-', marker='x', label="Zp阶数p 80bit, G阶数q 512bit")
ax.plot(x, y_A_160_128, color='maroon', linestyle='-', marker='o', label="Zp阶数p 160bit, G阶数q 128bit")
ax.plot(x, y_A_160_256, color='r', linestyle='-', marker='s', label="Zp阶数p 160bit, G阶数q 256bit")
ax.plot(x, y_A_160_512, color='b', linestyle='-', marker='x', label="Zp阶数p 160bit, G阶数q 512bit")

ax.xaxis.set_major_locator(ticker.MultipleLocator(10))
ax.legend(loc='upper left', prop={"size": 10})
ax.set_xlabel('区块链节点个数', size=13)
ax.set_ylabel('耗时(ms)', size=13)
ax.grid(True, linestyle="--", alpha=0.5)
plt.xlim(xmin=10, xmax=130)
plt.ylim(ymax=250)
plt.savefig("CostOfDifferentParams", dpi=150)
plt.show()
