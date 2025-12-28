#!/bin/bash
# Game101 一键设置脚本

set -e

echo "======================================"
echo "  Game101 项目设置"
echo "======================================"
echo ""

# 检查 uv 是否已安装
if ! command -v uv &> /dev/null; then
    echo "❌ uv 未安装"
    echo ""
    echo "正在安装 uv..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    
    # 重新加载环境
    export PATH="$HOME/.cargo/bin:$PATH"
    
    echo ""
    echo "✓ uv 安装完成"
    echo ""
    echo "⚠️  请运行以下命令重新加载 shell 配置："
    echo "    source ~/.zshrc  # 如果使用 zsh"
    echo "    source ~/.bashrc # 如果使用 bash"
    echo ""
    echo "然后重新运行此脚本: ./setup.sh"
    exit 0
else
    echo "✓ uv 已安装: $(which uv)"
fi

echo ""
echo "📦 安装项目依赖..."
echo "选择安装方式："
echo "  1) 使用 pip3 (推荐)"
echo "  2) 使用 uv"
read -p "请选择 (1/2, 默认 1): " install_choice
install_choice=${install_choice:-1}

if [ "$install_choice" = "2" ]; then
    uv pip install opencv-python numpy matplotlib
else
    pip3 install opencv-python numpy matplotlib
fi

echo ""
echo "🎨 生成测试图像..."
python3 src/generate_sample.py

echo ""
echo "======================================"
echo "  ✓ 设置完成！"
echo "======================================"
echo ""
echo "快速开始："
echo "  1. 运行演示启动器: python3 run_demo.py"
echo "  2. 查看快速入门: cat QUICKSTART.md"
echo "  3. 详细安装说明: cat INSTALL.md"
echo ""
echo "常用命令："
echo "  python3 src/generate_sample.py  - 生成测试图像"
echo "  python3 src/dft.py             - 基础 DFT 演示"
echo "  python3 src/dft_advanced.py    - 高级滤波演示"
echo ""

