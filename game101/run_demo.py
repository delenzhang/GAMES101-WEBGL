#!/usr/bin/env python3
"""
Game101 演示启动器
提供交互式菜单来运行不同的演示程序
"""
import os
import sys


def print_banner():
    """打印欢迎横幅"""
    print("\n" + "="*60)
    print("    Game101 - 图像离散傅里叶变换（DFT）演示")
    print("="*60 + "\n")


def print_menu():
    """打印菜单选项"""
    print("请选择要运行的演示：\n")
    print("  1. 生成测试图像")
    print("  2. 基础 DFT 演示（频谱可视化 + 逆变换）")
    print("  3. 高级 DFT 演示（频率域滤波）")
    print("  4. 查看项目信息")
    print("  0. 退出\n")


def check_images_exist():
    """检查是否存在测试图像"""
    if not os.path.exists('imgs'):
        return False
    
    sample_files = ['sample.jpg', 'stripes.png', 'square.png']
    for filename in sample_files:
        if os.path.exists(os.path.join('imgs', filename)):
            return True
    return False


def run_generate_samples():
    """运行测试图像生成"""
    print("\n" + "-"*60)
    print("正在生成测试图像...")
    print("-"*60 + "\n")
    os.system('python src/generate_sample.py')
    print("\n按 Enter 键返回主菜单...")
    input()


def run_basic_dft():
    """运行基础 DFT 演示"""
    if not check_images_exist():
        print("\n⚠️  警告: 未找到测试图像！")
        print("建议先运行选项 1 生成测试图像。\n")
        choice = input("是否继续？(y/n): ").strip().lower()
        if choice != 'y':
            return
    
    print("\n" + "-"*60)
    print("正在运行基础 DFT 演示...")
    print("-"*60 + "\n")
    print("💡 提示:")
    print("  - 第一个窗口显示原图和频谱对比")
    print("  - 第二个窗口显示重构后的图像")
    print("  - 按任意键关闭窗口\n")
    
    input("按 Enter 键开始...")
    os.system('python src/dft.py')
    print("\n按 Enter 键返回主菜单...")
    input()


def run_advanced_dft():
    """运行高级 DFT 演示"""
    if not check_images_exist():
        print("\n⚠️  警告: 未找到测试图像！")
        print("建议先运行选项 1 生成测试图像。\n")
        choice = input("是否继续？(y/n): ").strip().lower()
        if choice != 'y':
            return
    
    print("\n" + "-"*60)
    print("正在运行高级 DFT 演示（频率域滤波）...")
    print("-"*60 + "\n")
    print("💡 提示:")
    print("  - 低通滤波: 保留低频，图像变模糊")
    print("  - 高通滤波: 保留高频，边缘增强")
    print("  - 截止频率越小，滤波效果越强\n")
    
    input("按 Enter 键开始...")
    os.system('python src/dft_advanced.py')
    print("\n按 Enter 键返回主菜单...")
    input()


def show_info():
    """显示项目信息"""
    print("\n" + "-"*60)
    print("项目信息")
    print("-"*60 + "\n")
    
    print("📦 项目名称: Game101")
    print("📝 描述: 图像离散傅里叶变换（DFT）处理项目")
    print("🔧 主要功能:")
    print("  - 图像傅里叶变换和逆变换")
    print("  - 频谱可视化")
    print("  - 频率域滤波（低通/高通）")
    print("\n📚 技术栈:")
    print("  - Python 3.8+")
    print("  - OpenCV (图像处理)")
    print("  - NumPy (数值计算)")
    print("  - Matplotlib (可视化)")
    print("  - uv (包管理)")
    
    print("\n📁 项目结构:")
    print("  game101/")
    print("  ├── imgs/              # 图像文件")
    print("  ├── src/")
    print("  │   ├── dft.py        # 基础 DFT")
    print("  │   ├── dft_advanced.py  # 高级滤波")
    print("  │   └── generate_sample.py  # 生成测试图像")
    print("  ├── pyproject.toml    # 项目配置")
    print("  ├── README.md         # 详细文档")
    print("  └── QUICKSTART.md     # 快速入门")
    
    print("\n📖 更多信息:")
    print("  - 详细文档: README.md")
    print("  - 快速入门: QUICKSTART.md")
    print("  - GitHub: (在此添加你的仓库链接)")
    
    print("\n按 Enter 键返回主菜单...")
    input()


def main():
    """主函数"""
    while True:
        # 清屏（跨平台）
        os.system('clear' if os.name == 'posix' else 'cls')
        
        print_banner()
        print_menu()
        
        try:
            choice = input("请输入选项 (0-4): ").strip()
            
            if choice == '0':
                print("\n感谢使用 Game101！再见！👋\n")
                sys.exit(0)
            elif choice == '1':
                run_generate_samples()
            elif choice == '2':
                run_basic_dft()
            elif choice == '3':
                run_advanced_dft()
            elif choice == '4':
                show_info()
            else:
                print("\n❌ 无效的选项，请重新选择")
                input("按 Enter 键继续...")
        
        except KeyboardInterrupt:
            print("\n\n感谢使用 Game101！再见！👋\n")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ 发生错误: {e}")
            input("按 Enter 键继续...")


if __name__ == '__main__':
    main()

