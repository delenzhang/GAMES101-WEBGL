"""
生成测试图像的脚本
用于创建一些简单的测试图像来演示 DFT 效果
"""
import cv2
import numpy as np
import os


def generate_sample_images():
    """生成多个测试图像用于 DFT 演示"""
    
    # 创建 imgs 目录（如果不存在）
    os.makedirs('imgs', exist_ok=True)
    
    # 1. 简单的条纹图像（明显的频率特征）
    print("生成条纹图像...")
    img_size = 256
    stripe_img = np.zeros((img_size, img_size), dtype=np.uint8)
    stripe_width = 10
    for i in range(0, img_size, stripe_width * 2):
        stripe_img[:, i:i+stripe_width] = 255
    cv2.imwrite('imgs/stripes.png', stripe_img)
    
    # 2. 方形图像
    print("生成方形图像...")
    square_img = np.zeros((img_size, img_size), dtype=np.uint8)
    cv2.rectangle(square_img, (64, 64), (192, 192), 255, -1)
    cv2.imwrite('imgs/square.png', square_img)
    
    # 3. 圆形图像
    print("生成圆形图像...")
    circle_img = np.zeros((img_size, img_size), dtype=np.uint8)
    cv2.circle(circle_img, (128, 128), 64, 255, -1)
    cv2.imwrite('imgs/circle.png', circle_img)
    
    # 4. 渐变图像
    print("生成渐变图像...")
    gradient_img = np.linspace(0, 255, img_size, dtype=np.uint8)
    gradient_img = np.tile(gradient_img, (img_size, 1))
    cv2.imwrite('imgs/gradient.png', gradient_img)
    
    # 5. 棋盘图像
    print("生成棋盘图像...")
    checkerboard = np.zeros((img_size, img_size), dtype=np.uint8)
    square_size = 32
    for i in range(0, img_size, square_size):
        for j in range(0, img_size, square_size):
            if ((i // square_size) + (j // square_size)) % 2 == 0:
                checkerboard[i:i+square_size, j:j+square_size] = 255
    cv2.imwrite('imgs/checkerboard.png', checkerboard)
    
    # 6. 随机噪声图像
    print("生成噪声图像...")
    noise_img = np.random.randint(0, 256, (img_size, img_size), dtype=np.uint8)
    cv2.imwrite('imgs/noise.png', noise_img)
    
    # 创建默认的 sample.jpg（使用条纹图像）
    cv2.imwrite('imgs/sample.jpg', stripe_img)
    
    print("\n✓ 所有测试图像已生成在 imgs/ 目录下：")
    print("  - sample.jpg (默认图像)")
    print("  - stripes.png (条纹图像 - 观察频率峰值)")
    print("  - square.png (方形)")
    print("  - circle.png (圆形)")
    print("  - gradient.png (渐变)")
    print("  - checkerboard.png (棋盘)")
    print("  - noise.png (随机噪声)")


if __name__ == '__main__':
    generate_sample_images()

