# 使用说明

## 目录

1. [环境配置](#环境配置)
2. [基础使用](#基础使用)
3. [高级功能](#高级功能)
4. [自定义开发](#自定义开发)
5. [常见问题](#常见问题)

---

## 环境配置

### 方法 1: 使用自动设置脚本（推荐）

```bash
./setup.sh
```

这个脚本会自动：
- 检查并安装 uv
- 安装所有依赖
- 生成测试图像

### 方法 2: 手动设置

```bash
# 1. 安装 uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. 安装依赖
uv pip install opencv-python numpy matplotlib

# 3. 生成测试图像
uv run python src/generate_sample.py
```

---

## 基础使用

### 1. 交互式演示启动器（推荐新手）

```bash
python3 run_demo.py
```

这会显示一个交互式菜单，包含所有演示选项。

### 2. 直接运行脚本

#### 生成测试图像

```bash
python3 src/generate_sample.py
```

生成的图像：
- `sample.jpg` - 默认图像（条纹）
- `stripes.png` - 条纹图像
- `square.png` - 方形
- `circle.png` - 圆形
- `gradient.png` - 渐变
- `checkerboard.png` - 棋盘
- `noise.png` - 随机噪声

#### 基础 DFT 演示

```bash
python3 src/dft.py
```

功能：
- 读取图像并转换为灰度
- 执行傅里叶变换
- 显示频谱幅度
- 执行逆变换重构图像

#### 高级滤波演示

```bash
python3 src/dft_advanced.py
```

功能：
- 低通滤波（模糊效果）
- 高通滤波（边缘增强）
- 可视化滤波器掩码
- 对比原图和滤波结果

---

## 高级功能

### 使用自己的图像

1. **放置图像文件**

```bash
cp /path/to/your/image.jpg imgs/myimage.jpg
```

2. **修改脚本**

编辑 `src/dft.py`:

```python
image_path = 'imgs/myimage.jpg'
```

3. **运行**

```bash
python3 src/dft.py
```

### 调整滤波参数

在 `src/dft_advanced.py` 中：

```python
# 修改截止频率（默认 30）
cutoff = 50  # 更大的值 = 更弱的滤波

# 或者在运行时输入
python3 src/dft_advanced.py
# 然后在提示时输入截止频率
```

### 批量处理图像

创建自己的脚本：

```python
import os
import cv2
from src.dft import process_image  # 假设你将处理逻辑封装成函数

images_dir = 'imgs/'
for filename in os.listdir(images_dir):
    if filename.endswith(('.jpg', '.png', '.jpeg')):
        image_path = os.path.join(images_dir, filename)
        process_image(image_path)
```

---

## 自定义开发

### 项目结构理解

```
game101/
├── src/
│   ├── __init__.py           # 包初始化
│   ├── dft.py                # 基础 DFT 实现
│   ├── dft_advanced.py       # 高级滤波功能
│   └── generate_sample.py    # 测试图像生成器
├── imgs/                      # 图像文件目录
├── pyproject.toml             # 项目配置
├── Makefile                   # 快捷命令
├── run_demo.py                # 演示启动器
├── setup.sh                   # 自动设置脚本
└── README.md                  # 详细文档
```

### 添加新功能

#### 示例：添加带通滤波器

创建 `src/dft_bandpass.py`:

```python
import cv2
import numpy as np
import matplotlib.pyplot as plt

def bandpass_filter(image, low_cutoff, high_cutoff):
    """带通滤波器：保留特定频率范围"""
    img_float = np.float32(image)
    dft = cv2.dft(img_float, flags=cv2.DFT_COMPLEX_OUTPUT)
    dft_shift = np.fft.fftshift(dft)
    
    rows, cols = image.shape
    center = (cols // 2, rows // 2)
    
    # 创建带通掩码
    y, x = np.ogrid[:rows, :cols]
    distance = np.sqrt((x - center[0])**2 + (y - center[1])**2)
    mask = ((distance >= low_cutoff) & (distance <= high_cutoff)).astype(np.float32)
    
    # 应用掩码
    filtered_dft = dft_shift.copy()
    filtered_dft[:, :, 0] *= mask
    filtered_dft[:, :, 1] *= mask
    
    # 逆变换
    idft_shift = np.fft.ifftshift(filtered_dft)
    img_back = cv2.idft(idft_shift)
    img_back = cv2.magnitude(img_back[:, :, 0], img_back[:, :, 1])
    
    cv2.normalize(img_back, img_back, 0, 255, cv2.NORM_MINMAX)
    return np.uint8(img_back)

# 使用示例
if __name__ == '__main__':
    image = cv2.imread('imgs/sample.jpg', cv2.IMREAD_GRAYSCALE)
    result = bandpass_filter(image, low_cutoff=20, high_cutoff=50)
    
    plt.subplot(121), plt.imshow(image, cmap='gray')
    plt.title('Original')
    plt.subplot(122), plt.imshow(result, cmap='gray')
    plt.title('Bandpass Filtered')
    plt.show()
```

运行：
```bash
python3 src/dft_bandpass.py
```

### 开发工具

#### 代码格式化

```bash
python3 -m black src/
```

#### 代码检查

```bash
python3 -m flake8 src/
```

#### 清理临时文件

```bash
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
find . -type f -name "*.pyc" -delete
```

---

## 常见问题

### Q1: 为什么选择 uv？

**A:** uv 是一个现代化的 Python 包管理器，具有以下优势：
- 速度快：比 pip 快 10-100 倍
- 依赖解析更准确
- 更好的缓存机制
- 支持项目隔离

### Q2: 图像显示窗口无法正常显示

**A:** macOS 用户可能需要配置 matplotlib 后端：

```python
import matplotlib
matplotlib.use('TkAgg')  # 或 'Qt5Agg'
```

### Q3: 如何理解频谱图？

**A:** 
- **中心亮点**：低频分量（整体亮度）
- **远离中心的点**：高频分量（细节、边缘）
- **对称性**：实数图像的频谱具有共轭对称性
- **亮度**：表示该频率的强度

### Q4: 低通和高通滤波的应用场景

**A:** 
- **低通滤波**：
  - 去噪（去除高频噪声）
  - 图像平滑
  - 模糊效果
  
- **高通滤波**：
  - 边缘检测
  - 锐化
  - 细节增强

### Q5: 如何选择截止频率？

**A:** 
- 图像尺寸 256×256:
  - 低值 (10-20): 强滤波效果
  - 中值 (30-50): 适中效果
  - 高值 (60-100): 微弱效果
- 可以根据实际效果调整

### Q6: 能处理彩色图像吗？

**A:** 当前版本处理灰度图像。要处理彩色图像，需要：

```python
# 分离通道
b, g, r = cv2.split(image)

# 对每个通道分别进行 DFT
dft_b = cv2.dft(np.float32(b), flags=cv2.DFT_COMPLEX_OUTPUT)
dft_g = cv2.dft(np.float32(g), flags=cv2.DFT_COMPLEX_OUTPUT)
dft_r = cv2.dft(np.float32(r), flags=cv2.DFT_COMPLEX_OUTPUT)

# ... 处理 ...

# 合并通道
result = cv2.merge([b_back, g_back, r_back])
```

### Q7: DFT 和 FFT 有什么区别？

**A:** 
- **DFT** (离散傅里叶变换): 算法概念，时间复杂度 O(N²)
- **FFT** (快速傅里叶变换): DFT 的快速算法，时间复杂度 O(N log N)
- OpenCV 的 `cv2.dft()` 内部使用 FFT 算法实现

### Q8: 如何保存处理结果？

**A:** 

```python
# 在 dft.py 或 dft_advanced.py 中添加
cv2.imwrite('output/result.png', img_back)
```

或使用 matplotlib：

```python
plt.savefig('output/spectrum.png', dpi=300, bbox_inches='tight')
```

---

## 性能优化建议

1. **使用合适的图像尺寸**
   - FFT 在 2 的幂次大小时最快 (128, 256, 512, 1024)
   - 可以使用 `cv2.getOptimalDFTSize()` 获取最优尺寸

2. **批量处理时重用计算**
   - 如果多次使用相同的滤波器，预先计算掩码

3. **使用 NumPy 的 FFT**
   - 对于某些操作，`np.fft` 可能比 `cv2.dft` 更快

---

## 进一步学习

### 推荐资源

- [OpenCV 傅里叶变换教程](https://docs.opencv.org/master/d8/d01/tutorial_discrete_fourier_transform.html)
- [数字图像处理（冈萨雷斯）](https://www.imageprocessingplace.com/)
- [Python 图像处理实战](https://github.com/topics/image-processing)

### 实验建议

1. 尝试不同类型的图像（自然图像、文字、纹理）
2. 观察不同滤波参数的效果
3. 实现其他类型的滤波器（高斯、巴特沃斯）
4. 尝试图像去噪、锐化等应用

---

## 贡献与反馈

如有问题或建议，欢迎：
- 提交 Issue
- 发起 Pull Request
- 分享你的使用案例

---

**祝使用愉快！** 🎉

