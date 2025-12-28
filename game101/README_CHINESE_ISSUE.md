# ⚠️ 中文显示问题说明

## 当前状态

项目已经配置好了中文字体支持，但可能需要您的系统有相应的中文字体。

## 快速测试

```bash
# 1. 运行测试脚本
python3 test_chinese.py

# 2. 如果测试通过，运行主程序
python3 src/dft.py
```

## 如果中文仍然显示为方框

请查看以下文档：

1. **快速修复**: `FIX_CHINESE.md` （推荐先看这个）
2. **详细指南**: `docs/CHINESE_FONT.md`
3. **安装说明**: `INSTALL.md` 

## 最简单的解决方法

### macOS 用户

macOS 自带中文字体，应该可以直接使用。如果不行：

```bash
# 清除缓存
rm -rf ~/.matplotlib

# 重新运行
python3 test_chinese.py
```

### Windows 用户

Windows 自带微软雅黑，应该可以直接使用。

### Linux 用户

需要安装中文字体：

```bash
# Ubuntu/Debian
sudo apt-get install fonts-wqy-microhei
fc-cache -fv

# 然后运行
python3 test_chinese.py
```

## 项目文件说明

- `test_chinese.py` - 中文显示测试脚本（独立运行）
- `src/dft.py` - 已配置中文支持
- `src/dft_advanced.py` - 已配置中文支持
- `FIX_CHINESE.md` - 详细的修复步骤

## 当前配置

所有 matplotlib 脚本都使用以下配置：

```python
import matplotlib
matplotlib.use('TkAgg')  # 确保使用正确的后端
import matplotlib.pyplot as plt
import platform

# 自动选择字体
system = platform.system()
if system == 'Darwin':  # macOS
    fonts = ['PingFang SC', 'Heiti SC', 'STHeiti', 'Arial Unicode MS']
elif system == 'Windows':
    fonts = ['Microsoft YaHei', 'SimHei', 'KaiTi']
else:  # Linux
    fonts = ['WenQuanYi Micro Hei', 'Noto Sans CJK SC']

plt.rcParams['font.sans-serif'] = fonts
plt.rcParams['axes.unicode_minus'] = False
```

## 需要帮助？

1. 先运行 `python3 test_chinese.py` 测试
2. 查看 `FIX_CHINESE.md` 中的解决方案
3. 如果还有问题，查看 `docs/CHINESE_FONT.md` 详细指南


