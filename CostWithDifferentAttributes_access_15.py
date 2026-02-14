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

plt.xticks(size=12)
plt.yticks(size=12)

x = [15, 20, 25, 30, 35, 40, 45]
y_encrypt = [69.33, 86.00, 114.50, 140.92, 160.08, 172.67, 202.25]
y_decrypt = [23.08, 21.67, 20.92, 23.42, 24.00, 21.92, 24.50]

ax.plot(x, y_encrypt, color='g', linestyle='-', marker='o', label="Encryption")
ax.plot(x, y_decrypt, color='darkorange', linestyle='-', marker='o', label="Decryption")

# ax.xaxis.set_major_locator(ticker.MultipleLocator(1))

ax.legend(loc='upper left', prop={"size": 10})
ax.set_xlabel('Number of access attributes', size=13)
ax.set_ylabel('Total time (ms)', size=13)
ax.grid(True, linestyle="--", alpha=0.5)
plt.ylim(ymin=0, ymax=250)
plt.savefig("CostOfDifferentAttributes1_en", dpi=150)
plt.show()
