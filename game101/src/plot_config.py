"""
Matplotlib 中文显示配置
解决 matplotlib 不支持中文显示的问题
"""
import matplotlib.pyplot as plt
import platform


def setup_chinese_font():
    """
    配置 matplotlib 支持中文显示
    根据不同操作系统自动选择合适的中文字体
    """
    system = platform.system()
    
    # 直接设置字体，不用try-except（matplotlib会自动fallback）
    if system == 'Darwin':  # macOS
        # macOS 系统字体
        fonts = [
            'PingFang SC',      # 苹方（推荐）
            'Heiti SC',         # 黑体
            'STHeiti',          # 华文黑体
            'Arial Unicode MS', # Arial Unicode
        ]
    elif system == 'Windows':  # Windows
        fonts = [
            'Microsoft YaHei',  # 微软雅黑（推荐）
            'SimHei',          # 黑体
            'KaiTi',           # 楷体
            'SimSun',          # 宋体
        ]
    else:  # Linux
        fonts = [
            'WenQuanYi Micro Hei',  # 文泉驿微米黑
            'Noto Sans CJK SC',     # 思源黑体
            'Droid Sans Fallback',  # Droid
        ]
    
    # 设置字体列表（matplotlib会按顺序尝试）
    plt.rcParams['font.sans-serif'] = fonts + ['DejaVu Sans']
    plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
    
    # 验证字体是否可用
    from matplotlib.font_manager import FontProperties
    try:
        # 尝试使用第一个字体
        fp = FontProperties(family=fonts[0])
        print(f"✓ 已配置中文字体: {', '.join(fonts[:2])}")
        return True
    except Exception as e:
        print(f"⚠️  字体配置警告: {e}")
        print(f"提示: 如果中文显示异常，请查看 docs/CHINESE_FONT.md")
        return False


def get_available_fonts():
    """
    获取系统中可用的中文字体列表
    
    Returns:
        list: 可用的字体名称列表
    """
    from matplotlib.font_manager import FontManager
    
    fm = FontManager()
    chinese_fonts = []
    
    # 常见中文字体关键词
    chinese_keywords = [
        'Chinese', 'SC', 'TC', 'CN', 'TW', 'HK',
        'Hei', 'Song', 'Kai', 'Fang', 'Ming',
        'STHeiti', 'SimHei', 'SimSun', 'KaiTi',
        'Microsoft', 'YaHei', 'PingFang',
        'WenQuanYi', 'Noto', 'CJK', 'Droid'
    ]
    
    for font in fm.ttflist:
        font_name = font.name
        for keyword in chinese_keywords:
            if keyword in font_name:
                if font_name not in chinese_fonts:
                    chinese_fonts.append(font_name)
                break
    
    return sorted(chinese_fonts)


def test_chinese_display():
    """
    测试中文显示是否正常
    """
    import numpy as np
    
    setup_chinese_font()
    
    # 创建测试图表
    x = np.linspace(0, 2 * np.pi, 100)
    y = np.sin(x)
    
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, label='正弦曲线')
    plt.title('中文显示测试 - 傅里叶变换')
    plt.xlabel('横轴（弧度）')
    plt.ylabel('纵轴（振幅）')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    print("\n测试图表已生成")
    print("如果标题和标签显示正常，说明中文配置成功！")
    print("如果显示为方框，请参考 INSTALL.md 安装中文字体")
    
    plt.show()


if __name__ == '__main__':
    print("=== Matplotlib 中文字体配置工具 ===\n")
    
    print("1. 检测可用的中文字体...")
    fonts = get_available_fonts()
    if fonts:
        print(f"\n找到 {len(fonts)} 个中文字体:")
        for i, font in enumerate(fonts[:10], 1):  # 只显示前10个
            print(f"  {i}. {font}")
        if len(fonts) > 10:
            print(f"  ... 还有 {len(fonts) - 10} 个字体")
    else:
        print("\n⚠️  未找到中文字体")
    
    print("\n2. 配置 matplotlib...")
    setup_chinese_font()
    
    print("\n3. 生成测试图表...")
    test_chinese_display()

