# 中文显示快速修复指南

## 问题现象

matplotlib 图表中的中文显示为方框 (□□□)。

## 快速解决方案

### 步骤 1: 安装依赖

```bash
pip3 install matplotlib opencv-python numpy
```

### 步骤 2: 运行测试脚本

```bash
python3 test_chinese.py
```

如果测试脚本中的中文正常显示，说明字体配置成功！

### 步骤 3: 运行项目

```bash
# 生成测试图像
python3 src/generate_sample.py

# 运行 DFT 演示（现在应该能看到中文）
python3 src/dft.py
```

---

## 如果仍然显示方框

### 方案 A: 检查系统字体（macOS）

```bash
# 查看 PingFang SC 字体是否存在
system_profiler SPFontsDataType | grep -i "pingfang\|heiti"
```

如果找不到，macOS 系统应该自带这些字体。尝试重启终端。

### 方案 B: 清除 matplotlib 缓存

```bash
# 删除缓存目录
rm -rf ~/.matplotlib
rm -rf ~/.cache/matplotlib

# 重新运行
python3 test_chinese.py
```

### 方案 C: 手动指定字体

编辑 `src/dft.py`，在文件开头添加：

```python
import matplotlib.pyplot as plt

# 手动指定字体（macOS）
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False
```

对于 Windows：
```python
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
```

对于 Linux：
```python
plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
# 注意：Linux 需要先安装中文字体
```

### 方案 D: 使用 Arial Unicode MS（通用方案）

这个字体在所有平台都比较通用：

```python
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False
```

---

## Linux 用户专用

Linux 系统通常不自带中文字体，需要安装：

### Ubuntu/Debian

```bash
sudo apt-get update
sudo apt-get install fonts-wqy-microhei fonts-wqy-zenhei xfonts-wqy
fc-cache -fv
```

### Fedora/CentOS

```bash
sudo yum install wqy-microhei-fonts wqy-zenhei-fonts
fc-cache -fv
```

### Arch Linux

```bash
sudo pacman -S wqy-microhei wqy-zenhei
fc-cache -fv
```

安装后重新运行：

```bash
python3 test_chinese.py
```

---

## 验证字体安装

### 方法 1: 使用命令行

```bash
# macOS/Linux
fc-list :lang=zh | head -10

# 或查找特定字体
fc-list | grep -i "pingfang\|heiti\|yahei"
```

### 方法 2: 使用 Python

```python
import matplotlib.font_manager as fm

# 查找所有中文字体
fonts = [f.name for f in fm.fontManager.ttflist 
         if 'PingFang' in f.name or 'Heiti' in f.name 
         or 'YaHei' in f.name or 'WenQuanYi' in f.name]

print("找到的中文字体:", set(fonts))
```

---

## 当前项目的配置

项目中的所有文件已经配置好了中文字体：

- ✅ `src/dft.py` - 已配置
- ✅ `src/dft_advanced.py` - 已配置  
- ✅ `test_chinese.py` - 测试脚本

配置代码：

```python
import matplotlib
matplotlib.use('TkAgg')  # 设置后端
import matplotlib.pyplot as plt
import platform

# 根据操作系统选择字体
system = platform.system()
if system == 'Darwin':  # macOS
    plt.rcParams['font.sans-serif'] = ['PingFang SC', 'Heiti SC', 'STHeiti']
elif system == 'Windows':
    plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
else:  # Linux
    plt.rcParams['font.sans-serif'] = ['WenQuanYi Micro Hei']
    
plt.rcParams['axes.unicode_minus'] = False
```

---

## 常见错误

### 错误 1: "RuntimeError: Invalid DISPLAY variable"

**原因**: Linux 系统没有图形界面或 DISPLAY 环境变量未设置

**解决**:
```bash
export DISPLAY=:0
```

或使用非交互式后端：
```python
import matplotlib
matplotlib.use('Agg')  # 保存图片而不显示
```

### 错误 2: 中文正常但负号显示为方框

**解决**:
```python
plt.rcParams['axes.unicode_minus'] = False
```

这行代码已经添加到所有文件中。

### 错误 3: macOS 上窗口无法显示

**解决**: 设置后端
```python
import matplotlib
matplotlib.use('TkAgg')  # 或 'Qt5Agg'
```

---

## 终极解决方案

如果以上所有方法都失败，使用英文标签：

```python
# src/dft.py 中
plt.title('Original Image')  # 替代中文
plt.title('Magnitude Spectrum')
```

或者保存图片而不显示：

```python
plt.savefig('output.png', dpi=300, bbox_inches='tight')
print("图表已保存为 output.png")
```

---

## 联系支持

如果问题仍未解决，请提供以下信息：

```bash
# 运行诊断命令
python3 -c "
import platform
import matplotlib
print('操作系统:', platform.system())
print('Python 版本:', platform.python_version())
print('Matplotlib 版本:', matplotlib.__version__)
print('当前后端:', matplotlib.get_backend())
"
```

并查看详细文档：`docs/CHINESE_FONT.md`


