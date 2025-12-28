"""
高级 DFT 示例：包含频率域滤波
演示如何在频率域进行低通和高通滤波
"""
import cv2
import numpy as np
import matplotlib
matplotlib.use('TkAgg')  # 设置后端
import matplotlib.pyplot as plt
import platform

# 配置中文字体
system = platform.system()
if system == 'Darwin':  # macOS
    plt.rcParams['font.sans-serif'] = ['PingFang SC', 'Heiti SC', 'STHeiti', 'Arial Unicode MS']
elif system == 'Windows':
    plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'KaiTi']
else:  # Linux
    plt.rcParams['font.sans-serif'] = ['WenQuanYi Micro Hei', 'Noto Sans CJK SC']
plt.rcParams['axes.unicode_minus'] = False


def create_circular_mask(shape, center, radius, low_pass=True):
    """
    创建圆形滤波器掩码
    
    Args:
        shape: 图像形状 (h, w)
        center: 圆心坐标 (cx, cy)
        radius: 半径
        low_pass: True 为低通滤波，False 为高通滤波
    
    Returns:
        滤波器掩码
    """
    h, w = shape
    y, x = np.ogrid[:h, :w]
    mask = (x - center[0])**2 + (y - center[1])**2 <= radius**2
    
    if not low_pass:
        mask = ~mask
    
    return mask.astype(np.float32)


def apply_frequency_filter(image, filter_type='lowpass', cutoff=30):
    """
    在频率域应用滤波器
    
    Args:
        image: 输入图像（灰度）
        filter_type: 'lowpass' 或 'highpass'
        cutoff: 截止频率（半径）
    
    Returns:
        滤波后的图像
    """
    # 转换为浮点数并进行 DFT
    img_float = np.float32(image)
    dft = cv2.dft(img_float, flags=cv2.DFT_COMPLEX_OUTPUT)
    dft_shift = np.fft.fftshift(dft)
    
    # 创建滤波器掩码
    rows, cols = image.shape
    center = (cols // 2, rows // 2)
    mask = create_circular_mask((rows, cols), center, cutoff, 
                                 low_pass=(filter_type == 'lowpass'))
    
    # 应用掩码（对实部和虚部都应用）
    filtered_dft = dft_shift.copy()
    filtered_dft[:, :, 0] = dft_shift[:, :, 0] * mask
    filtered_dft[:, :, 1] = dft_shift[:, :, 1] * mask
    
    # 逆变换
    idft_shift = np.fft.ifftshift(filtered_dft)
    img_back = cv2.idft(idft_shift)
    img_back = cv2.magnitude(img_back[:, :, 0], img_back[:, :, 1])
    
    # 归一化
    cv2.normalize(img_back, img_back, 0, 255, cv2.NORM_MINMAX)
    
    return np.uint8(img_back), mask


def visualize_filtering(image_path, cutoff=30):
    """
    可视化频率域滤波效果
    
    Args:
        image_path: 图像路径
        cutoff: 截止频率
    """
    # 读取图像
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    
    if image is None:
        print(f"错误：无法读取图像 '{image_path}'")
        return
    
    # 计算原始频谱
    img_float = np.float32(image)
    dft = cv2.dft(img_float, flags=cv2.DFT_COMPLEX_OUTPUT)
    dft_shift = np.fft.fftshift(dft)
    magnitude_spectrum = 20 * np.log(cv2.magnitude(dft_shift[:, :, 0], 
                                                     dft_shift[:, :, 1]) + 1)
    
    # 应用低通滤波
    lowpass_result, lowpass_mask = apply_frequency_filter(image, 'lowpass', cutoff)
    
    # 应用高通滤波
    highpass_result, highpass_mask = apply_frequency_filter(image, 'highpass', cutoff)
    
    # 创建图形显示
    fig, axes = plt.subplots(3, 3, figsize=(15, 15))
    
    # 第一行：原图
    axes[0, 0].imshow(image, cmap='gray')
    axes[0, 0].set_title('原始图像')
    axes[0, 0].axis('off')
    
    axes[0, 1].imshow(magnitude_spectrum, cmap='gray')
    axes[0, 1].set_title('原始频谱')
    axes[0, 1].axis('off')
    
    axes[0, 2].axis('off')
    
    # 第二行：低通滤波
    axes[1, 0].imshow(lowpass_result, cmap='gray')
    axes[1, 0].set_title(f'低通滤波结果\n(截止频率={cutoff})')
    axes[1, 0].axis('off')
    
    axes[1, 1].imshow(lowpass_mask, cmap='gray')
    axes[1, 1].set_title('低通滤波器掩码')
    axes[1, 1].axis('off')
    
    axes[1, 2].text(0.5, 0.5, '低通滤波:\n保留低频\n去除高频\n图像变模糊\n去除细节', 
                    ha='center', va='center', fontsize=12,
                    bbox=dict(boxstyle='round', facecolor='wheat'))
    axes[1, 2].axis('off')
    
    # 第三行：高通滤波
    axes[2, 0].imshow(highpass_result, cmap='gray')
    axes[2, 0].set_title(f'高通滤波结果\n(截止频率={cutoff})')
    axes[2, 0].axis('off')
    
    axes[2, 1].imshow(highpass_mask, cmap='gray')
    axes[2, 1].set_title('高通滤波器掩码')
    axes[2, 1].axis('off')
    
    axes[2, 2].text(0.5, 0.5, '高通滤波:\n保留高频\n去除低频\n边缘增强\n突出细节', 
                    ha='center', va='center', fontsize=12,
                    bbox=dict(boxstyle='round', facecolor='lightblue'))
    axes[2, 2].axis('off')
    
    plt.tight_layout()
    plt.show()


def main():
    """主函数"""
    print("=== 高级 DFT 频率域滤波演示 ===\n")
    
    # 默认图像路径
    image_path = 'imgs/5girl.jpg'
    
    # 让用户选择截止频率
    print(f"使用图像: {image_path}")
    print("提示: 截止频率越小，滤波效果越强")
    print("  - 推荐值: 20-50")
    print("  - 小值(10-20): 强滤波")
    print("  - 大值(50-100): 弱滤波\n")
    
    try:
        cutoff_input = input("请输入截止频率 (默认 30): ").strip()
        cutoff = int(cutoff_input) if cutoff_input else 30
    except ValueError:
        print("输入无效，使用默认值 30")
        cutoff = 30
    
    # 执行滤波和可视化
    visualize_filtering(image_path, cutoff)


if __name__ == '__main__':
    main()

