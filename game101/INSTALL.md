# 安装和运行指南

## 快速开始

### 方式 1: 直接使用 Python 运行（最简单）

```bash
# 1. 安装依赖
pip3 install opencv-python numpy matplotlib

# 2. 生成测试图像
python3 src/generate_sample.py

# 3. 运行基础 DFT 演示
python3 src/dft.py

# 4. 运行高级滤波演示
python3 src/dft_advanced.py
```

### 方式 2: 使用 uv（推荐用于依赖管理）

```bash
# 1. 安装 uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. 安装依赖
uv pip install opencv-python numpy matplotlib

# 3. 使用 uv 运行（指定 Python 版本）
uv run --python python3 python src/generate_sample.py
uv run --python python3 python src/dft.py
uv run --python python3 python src/dft_advanced.py
```

### 方式 3: 使用虚拟环境（推荐用于开发）

```bash
# 1. 创建虚拟环境
python3 -m venv .venv

# 2. 激活虚拟环境
source .venv/bin/activate  # macOS/Linux
# 或 Windows: .venv\Scripts\activate

# 3. 安装依赖
pip install opencv-python numpy matplotlib

# 4. 运行脚本
python src/dft.py
```

## 常见问题

### Q: 提示找不到 Python 3.8+？

**解决方案**:
```bash
# 检查 Python 版本
python3 --version

# 如果版本低于 3.8.1，请升级 Python
# macOS (使用 Homebrew)
brew install python@3.11

# 或下载最新版本
# https://www.python.org/downloads/
```

### Q: uv 找到了 Python 2.7 导致错误？

**解决方案**: 明确指定 Python 3
```bash
uv run --python python3 python src/dft.py
```

或者直接使用 python3：
```bash
python3 src/dft.py
```

### Q: 依赖安装失败？

**解决方案 1**: 使用国内镜像（中国用户）
```bash
pip3 install -i https://pypi.tuna.tsinghua.edu.cn/simple opencv-python numpy matplotlib
```

**解决方案 2**: 单独安装每个包
```bash
pip3 install opencv-python
pip3 install numpy
pip3 install matplotlib
```

## 验证安装

运行以下命令验证安装是否成功：

```bash
python3 -c "import cv2, numpy, matplotlib; print('✓ 所有依赖安装成功！')"
```

## 中文显示配置

### Matplotlib 中文字体问题

项目已经自动配置了中文字体支持。如果遇到中文显示为方框的问题：

#### macOS 系统

macOS 通常自带中文字体，无需额外配置。如果仍有问题：

```bash
# 检测可用字体
python3 src/plot_config.py
```

#### Windows 系统

Windows 系统通常自带微软雅黑，无需额外配置。

#### Linux 系统

需要安装中文字体：

```bash
# Ubuntu/Debian
sudo apt-get install fonts-wqy-microhei fonts-wqy-zenhei

# Fedora/CentOS
sudo yum install wqy-microhei-fonts wqy-zenhei-fonts

# Arch Linux
sudo pacman -S wqy-microhei wqy-zenhei
```

### 测试中文显示

运行字体配置工具：

```bash
python3 src/plot_config.py
```

这会：
1. 检测系统中的中文字体
2. 自动配置 matplotlib
3. 显示测试图表

如果测试图表中的中文正常显示，说明配置成功！

---

## 推荐的运行命令

为了避免 Python 版本问题，推荐使用以下命令：

```bash
# 生成测试图像
python3 src/generate_sample.py

# 基础 DFT 演示
python3 src/dft.py

# 高级滤波演示
python3 src/dft_advanced.py

# 交互式演示启动器
python3 run_demo.py
```

## 一键设置脚本

我们提供了自动化设置脚本：

```bash
./setup.sh
```

这个脚本会：
- 检查并安装 uv（可选）
- 安装所有依赖
- 生成测试图像
- 显示下一步操作指南

