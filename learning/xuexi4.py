import matplotlib.pyplot as plt
import pandas as pd

# 强制设置SimHei字体（Windows系统默认包含）
plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文显示
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 示例数据（附件1数据）
data = {
    '编号': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
           21, 22, 23, 24, 25, 26, 27, 28, 29, 30],
    'x_km': [0, 12, 5, 20, 25, 35, 18, 30, 10, 22, 38, 5, 15, 28, 30, 10, 20, 35, 8, 25, 32,
            15, 28, 38, 10, 20, 30, 5, 18, 35, 22],
    'y_km': [0, 8, 15, 30, 10, 22, 5, 35, 25, 18, 15, 8, 32, 5, 12, 10, 20, 30, 22, 25, 8,
            5, 20, 25, 30, 10, 18, 25, 30, 10, 35],
    '垃圾量_吨': [0, 1.2, 2.3, 1.8, 3.1, 2.7, 1.5, 2.9, 1.1, 2.4, 3, 1.7, 2.1, 3.2, 2.6, 1.9,
              2.5, 3.3, 1.3, 2.8, 3.4, 1.6, 2.2, 3.5, 1.4, 2, 3.6, 1, 2.3, 3.7, 1.9]
}
df = pd.DataFrame(data)

plt.figure(figsize=(12, 8))
sc = plt.scatter(df['x_km'], df['y_km'],
                s=df['垃圾量_吨']*100,
                c=df['垃圾量_吨'],
                cmap='viridis',
                alpha=0.7)

# 标注中文标签
for i, row in df.iterrows():
    if row['编号'] == 0:
        plt.text(row['x_km'], row['y_km'], '处理厂',
                ha='center', va='bottom',
                fontsize=12, weight='bold')
    else:
        plt.text(row['x_km'], row['y_km'], str(row['编号']),
                ha='center', va='center',
                fontsize=9)

plt.title('垃圾分类收集点分布（气泡大小=垃圾量）', fontsize=16, pad=20)
plt.xlabel('X坐标（公里）', fontsize=12)
plt.ylabel('Y坐标（公里）', fontsize=12)
plt.colorbar(sc, label='垃圾量（吨）')
plt.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.savefig('中文散点图_SimHei.png', dpi=300)
plt.show()

