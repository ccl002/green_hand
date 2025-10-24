
import matplotlib.pyplot as plt
import numpy as np

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False  # 正确显示负号

# 频率数据，单位：×10^14 Hz
frequency = np.array([8.22, 7.41, 6.88, 5.49, 5.19]) * 1e14
# 截止电压数据，单位：V
cutoff_voltage = np.array([1.630, 1.311, 1.044, 0.627, 0.562])

# 绘制散点图
plt.scatter(frequency, cutoff_voltage, label='数据点')

# 进行线性拟合
z = np.polyfit(frequency, cutoff_voltage, 1)
p = np.poly1d(z)
plt.plot(frequency, p(frequency), "r--", label='线性回归线')

# 添加坐标轴标签和标题
plt.xlabel('频率 (Hz)')
plt.ylabel('截止电压 (V)')
plt.title('频率与截止电压的关系')

# 添加图例
plt.legend()

# 添加网格线
plt.grid(True, linestyle='--', alpha=0.7)

# 显示图像
plt.show()


