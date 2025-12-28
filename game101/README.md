# Game101 - 图像离散傅里叶变换 (DFT) 项目

这是一个使用 Python 和 OpenCV 实现图像离散傅里叶变换（DFT）的教学项目。

## 功能特性

- 对灰度图像进行傅里叶变换
- 可视化频谱幅度
- 执行逆傅里叶变换重构图像
- 频谱中心化处理

## 环境要求

- Python >= 3.8
- uv 包管理器

## 安装步骤

### 1. 安装 uv（如果还没有安装）

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# 或使用 pip
pip install uv
```

### 2. 克隆项目并安装依赖

```bash
cd game101
uv sync
```

或者手动安装依赖：

```bash
uv pip install opencv-python numpy matplotlib
```

## 使用方法

### 基本使用

```bash
# 方式 1: 直接使用 Python 3（推荐）
python3 src/dft.py

# 方式 2: 使用 uv（如果已安装）
uv run --python python3 python src/dft.py
```

### 使用自己的图像

将你的图像放在 `imgs/` 目录下，然后在代码中修改图像路径：

```python
image = cv2.imread('imgs/your_image.jpg', cv2.IMREAD_GRAYSCALE)
```

## 项目结构

```
game101/
├── imgs/                  # 图像文件目录
├── src/
│   └── dft.py            # DFT 核心实现
├── pyproject.toml        # 项目配置和依赖
├── README.md             # 项目说明文档
└── .gitignore           # Git 忽略文件
```

## 开发指南

### 安装开发依赖

```bash
uv pip install -e ".[dev]"
```

### 代码格式化

```bash
uv run black src/
```

### 运行测试

```bash
uv run pytest
```

## 技术说明

### 离散傅里叶变换 (DFT)

DFT 可以将图像从空间域转换到频率域，帮助我们：

- 分析图像的频率成分
- 实现频率域滤波（低通、高通、带通等）
- 图像压缩
- 图像增强

### 主要步骤

1. **读取图像**：加载灰度图像
2. **傅里叶变换**：使用 `cv2.dft()` 进行变换
3. **频谱中心化**：使用 `np.fft.fftshift()` 将零频率移到中心
4. **可视化**：显示原图和频谱幅度
5. **逆变换**：使用 `cv2.idft()` 重构图像

## 示例输出

程序会显示两个窗口：
- 第一个窗口：原始图像和频谱幅度对比
- 第二个窗口：重构后的图像

## 常见问题

**Q: 为什么要使用 uv？**
A: uv 是一个极快的 Python 包管理器，比 pip 快 10-100 倍，并提供更好的依赖解析。

**Q: 如何处理彩色图像？**
A: 当前版本只处理灰度图像。如果要处理彩色图像，需要分别对 R、G、B 三个通道进行 DFT。

**Q: 频谱图中心的亮点是什么？**
A: 中心的亮点代表低频分量（直流分量），包含图像的整体亮度信息。

**Q: 中文显示为方框？**
A: 项目已自动配置中文字体。如果仍有问题，运行 `python3 src/plot_config.py` 测试字体配置，或查看 `docs/CHINESE_FONT.md` 获取详细解决方案。

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 相关资源

- [OpenCV 官方文档](https://docs.opencv.org/)
- [NumPy 傅里叶变换](https://numpy.org/doc/stable/reference/routines.fft.html)
- [数字图像处理基础](https://en.wikipedia.org/wiki/Digital_image_processing)

