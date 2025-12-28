#!/usr/bin/env python3
"""
快速测试中文显示
"""
import matplotlib
matplotlib.use('TkAgg')  # 使用 TkAgg 后端

import matplotlib.pyplot as plt
import numpy as np
import platform

# 配置中文字体
system = platform.system()
print(f"系统: {system}")

if system == 'Darwin':  # macOS
    plt.rcParams['font.sans-serif'] = ['PingFang SC', 'Heiti SC', 'STHeiti', 'Arial Unicode MS']
elif system == 'Windows':
    plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'KaiTi']
else:  # Linux
    plt.rcParams['font.sans-serif'] = ['WenQuanYi Micro Hei', 'Noto Sans CJK SC']

plt.rcParams['axes.unicode_minus'] = False

print(f"已配置字体: {plt.rcParams['font.sans-serif']}")

# 创建测试图
x = np.linspace(0, 2*np.pi, 100)
y = np.sin(x)

plt.figure(figsize=(10, 6))
plt.plot(x, y, 'b-', linewidth=2, label='正弦波')
plt.plot(x, np.cos(x), 'r--', linewidth=2, label='余弦波')

plt.title('中文显示测试 - 傅里叶变换', fontsize=16, fontweight='bold')
plt.xlabel('横轴（弧度）', fontsize=12)
plt.ylabel('纵轴（振幅）', fontsize=12)
plt.legend(fontsize=12)
plt.grid(True, alpha=0.3)

# 添加文字说明
plt.text(3, 0.5, '这是中文测试文字', fontsize=14, 
         bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.5))

print("\n如果窗口中的中文正常显示，说明配置成功！")
print("如果显示为方框 □，请查看 docs/CHINESE_FONT.md")

plt.tight_layout()
plt.show()


