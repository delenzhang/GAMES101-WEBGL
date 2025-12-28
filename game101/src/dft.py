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

# 1. 读取图像，并转换为灰度图
# 请将下面的路径替换为你自己的图像路径
# 例如：image = cv2.imread('imgs/sample.jpg', cv2.IMREAD_GRAYSCALE)
image_path = 'imgs/5girl.jpg'
image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

if image is None:
    print(f"错误：无法读取图像 '{image_path}'")
    print("请确保：")
    print("1. 图像文件存在于指定路径")
    print("2. 图像格式正确（支持 jpg, png, bmp 等）")
    print("3. 路径拼写正确")
    exit(1)

# 2. 执行傅里叶变换
# 先将图像像素值转换为浮点数，便于计算
image_float = np.float32(image)
# 使用cv2.dft进行傅里叶变换，flags=cv2.DFT_COMPLEX_OUTPUT确保输出双通道（实部+虚部）
dft = cv2.dft(image_float, flags=cv2.DFT_COMPLEX_OUTPUT)
# 将频谱零频率分量移到中心，便于观察
dft_shift = np.fft.fftshift(dft)
# 计算幅度谱（用于可视化）
magnitude_spectrum = 20 * np.log(cv2.magnitude(dft_shift[:,:,0], dft_shift[:,:,1]))

# 3. 可视化原图与频谱
plt.figure(figsize=(12, 5))
plt.subplot(121), plt.imshow(image, cmap='gray')
plt.title('原始图像'), plt.xticks([]), plt.yticks([])
plt.subplot(122), plt.imshow(magnitude_spectrum, cmap='gray')
plt.title('频谱幅度'), plt.xticks([]), plt.yticks([])
plt.tight_layout()
plt.show()

# 4. 逆变换示例（将移位的频谱移回后，进行逆变换）
# 将中心化的频谱移回
idft_shift = np.fft.ifftshift(dft_shift)
# 进行逆傅里叶变换
img_back = cv2.idft(idft_shift)
# 计算幅度，还原图像
img_back = cv2.magnitude(img_back[:,:,0], img_back[:,:,1])
# 可选：归一化显示
cv2.normalize(img_back, img_back, 0, 255, cv2.NORM_MINMAX)
img_back = np.uint8(img_back)

# 显示还原后的图像
cv2.imshow('重构图像', img_back)
cv2.waitKey(0)
cv2.destroyAllWindows()