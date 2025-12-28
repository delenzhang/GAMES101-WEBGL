# 快速入门指南

## 5 分钟上手 Game101

### 步骤 1: 安装 uv

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# 或使用 Homebrew (macOS)
brew install uv
```

### 步骤 2: 安装项目依赖

```bash
cd game101
uv sync
```

或者直接安装依赖：

```bash
uv pip install opencv-python numpy matplotlib
```

### 步骤 3: 生成测试图像

```bash
python3 src/generate_sample.py
```

这会在 `imgs/` 目录下生成多个测试图像。

### 步骤 4: 运行基础 DFT 示例

```bash
python3 src/dft.py
```

你会看到：
- 一个窗口显示原始图像和频谱对比
- 另一个窗口显示重构后的图像

### 步骤 5: 尝试高级滤波功能

```bash
python3 src/dft_advanced.py
```

这会展示频率域的低通和高通滤波效果。

## 常用命令速查

```bash
# 生成测试图像
python3 src/generate_sample.py

# 基础 DFT 演示
python3 src/dft.py

# 高级滤波演示
python3 src/dft_advanced.py

# 交互式演示启动器
python3 run_demo.py

# 更新依赖
pip3 install --upgrade opencv-python numpy matplotlib

# 查看已安装的包
pip3 list | grep -E "opencv|numpy|matplotlib"
```

## 使用自己的图像

1. 将图像放入 `imgs/` 目录
2. 修改 `src/dft.py` 中的图像路径：

```python
image_path = 'imgs/your_image.jpg'
```

3. 运行脚本：

```bash
python3 src/dft.py
```

## 推荐的测试图像

- **stripes.png**: 观察明显的频率峰值
- **square.png**: 观察矩形的频谱特征
- **checkerboard.png**: 观察周期性图案的频谱
- **noise.png**: 观察随机噪声的频谱分布

## 下一步

- 阅读 [README.md](README.md) 了解更多技术细节
- 修改代码尝试不同的滤波参数
- 使用自己的图像进行实验

## 遇到问题？

### 问题：找不到 uv 命令
**解决**: 确保 uv 已正确安装并添加到 PATH

```bash
# 检查 uv 是否安装
which uv

# 重新加载 shell 配置
source ~/.zshrc  # 或 source ~/.bashrc
```

### 问题：无法读取图像
**解决**: 检查图像路径和格式

```bash
# 确保 imgs 目录存在
ls imgs/

# 生成测试图像
python3 src/generate_sample.py
```

### 问题：matplotlib 显示窗口问题
**解决**: macOS 上可能需要配置后端

```python
import matplotlib
matplotlib.use('TkAgg')  # 或 'Qt5Agg'
```

### 问题：中文显示为方框
**解决**: 运行字体配置测试

```bash
# 测试并配置中文字体
python3 src/plot_config.py
```

项目已自动配置中文字体支持。详细说明请查看 `docs/CHINESE_FONT.md`

