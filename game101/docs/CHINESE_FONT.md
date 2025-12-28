# Matplotlib 中文字体配置指南

## 问题说明

Matplotlib 默认不支持中文显示，中文字符会显示为方框 (□□□)。

## 自动解决方案（推荐）

项目已经包含了自动中文字体配置，使用 `src/plot_config.py` 模块。

### 使用方法

所有使用 matplotlib 的脚本都已自动配置：

```python
from plot_config import setup_chinese_font
setup_chinese_font()
```

### 测试配置

运行字体配置工具：

```bash
python3 src/plot_config.py
```

这会：
1. 自动检测系统中的中文字体
2. 选择最合适的字体配置 matplotlib
3. 显示测试图表验证

---

## 手动解决方案

如果自动配置失败，可以手动设置。

### macOS 系统

macOS 自带多种中文字体，推荐使用：

```python
import matplotlib.pyplot as plt

# 方法 1: 使用苹方（推荐）
plt.rcParams['font.sans-serif'] = ['PingFang SC']
plt.rcParams['axes.unicode_minus'] = False

# 方法 2: 使用黑体
plt.rcParams['font.sans-serif'] = ['Heiti SC']
plt.rcParams['axes.unicode_minus'] = False
```

### Windows 系统

Windows 自带微软雅黑：

```python
import matplotlib.pyplot as plt

# 使用微软雅黑
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 或使用黑体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
```

### Linux 系统

需要先安装中文字体：

#### Ubuntu/Debian

```bash
# 安装文泉驿微米黑
sudo apt-get update
sudo apt-get install fonts-wqy-microhei fonts-wqy-zenhei

# 刷新字体缓存
fc-cache -fv
```

#### Fedora/CentOS

```bash
sudo yum install wqy-microhei-fonts wqy-zenhei-fonts
fc-cache -fv
```

#### Arch Linux

```bash
sudo pacman -S wqy-microhei wqy-zenhei
fc-cache -fv
```

然后在代码中配置：

```python
import matplotlib.pyplot as plt

# 使用文泉驿微米黑
plt.rcParams['font.sans-serif'] = ['WenQuanYi Micro Hei']
plt.rcParams['axes.unicode_minus'] = False

# 或使用思源黑体
plt.rcParams['font.sans-serif'] = ['Noto Sans CJK SC']
plt.rcParams['axes.unicode_minus'] = False
```

---

## 查看系统可用字体

### 方法 1: 使用我们的工具

```bash
python3 src/plot_config.py
```

### 方法 2: 使用 Python 代码

```python
from matplotlib.font_manager import FontManager
import matplotlib.pyplot as plt

# 获取所有字体
fm = FontManager()
fonts = [f.name for f in fm.ttflist]

# 筛选中文字体
chinese_fonts = [f for f in fonts if any(
    keyword in f for keyword in 
    ['Chinese', 'SC', 'Hei', 'Song', 'Kai', 'Ming', 'PingFang', 'YaHei', 'WenQuanYi']
)]

print("可用的中文字体：")
for font in sorted(set(chinese_fonts)):
    print(f"  - {font}")
```

### 方法 3: 使用命令行

```bash
# macOS/Linux
fc-list :lang=zh

# 或查看所有字体
fc-list | grep -i "chinese\|zh\|cn"
```

---

## 常见问题

### Q1: 配置后中文仍然显示为方框？

**解决方案**：

1. 确认字体已安装
```bash
# macOS
system_profiler SPFontsDataType | grep -i "chinese\|ping\|hei"

# Linux
fc-list :lang=zh
```

2. 清除 matplotlib 缓存
```bash
rm -rf ~/.matplotlib
rm -rf ~/.cache/matplotlib
```

3. 重启 Python 解释器

### Q2: 负号显示为方框？

**解决方案**：
```python
plt.rcParams['axes.unicode_minus'] = False
```

这一行代码解决负号显示问题。

### Q3: 想使用特定的字体？

**解决方案**：

1. 找到字体名称（使用上面的方法）
2. 手动设置：

```python
plt.rcParams['font.sans-serif'] = ['你的字体名称']
plt.rcParams['axes.unicode_minus'] = False
```

### Q4: Jupyter Notebook 中中文不显示？

**解决方案**：

在 notebook 的第一个 cell 中运行：

```python
%matplotlib inline
from src.plot_config import setup_chinese_font
setup_chinese_font()
```

---

## 全局配置（可选）

如果想让所有 matplotlib 项目都支持中文，可以修改配置文件：

### 找到配置文件位置

```python
import matplotlib
print(matplotlib.matplotlib_fname())
```

### 编辑配置文件

找到并修改以下行：

```
font.sans-serif: PingFang SC, Microsoft YaHei, WenQuanYi Micro Hei, DejaVu Sans
axes.unicode_minus: False
```

### 清除缓存

```bash
rm -rf ~/.matplotlib/*.cache
```

---

## 项目中的实现

项目中所有 Python 脚本都已经配置了中文支持：

### `src/plot_config.py`

中文字体配置模块，提供：
- `setup_chinese_font()` - 自动配置中文字体
- `get_available_fonts()` - 获取可用中文字体
- `test_chinese_display()` - 测试中文显示

### `src/dft.py`

```python
from plot_config import setup_chinese_font
setup_chinese_font()

# 之后的所有 plt 操作都支持中文
plt.title('原始图像')
plt.xlabel('横轴')
```

### `src/dft_advanced.py`

同样已经配置，所有中文标签和说明都能正常显示。

---

## 最佳实践

1. **使用自动配置**：让 `plot_config.py` 自动处理
2. **测试先行**：运行 `python3 src/plot_config.py` 测试
3. **系统字体**：优先使用系统自带字体
4. **避免硬编码**：不要在代码中硬编码特定字体名称

---

## 参考资源

- [Matplotlib 官方文档 - 字体](https://matplotlib.org/stable/tutorials/text/text_props.html)
- [文泉驿字体项目](http://wenq.org/)
- [思源黑体](https://github.com/adobe-fonts/source-han-sans)

---

**提示**：如果按照本指南操作后仍有问题，请运行 `python3 src/plot_config.py` 查看详细的字体检测信息。

