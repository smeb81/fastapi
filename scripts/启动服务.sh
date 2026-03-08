#!/bin/bash
echo "=== FastAPI 用户登录接口 - 启动脚本 ==="
echo

# 检查是否在虚拟环境中
if [ -z "$VIRTUAL_ENV" ]; then
    echo "提示: 建议在虚拟环境中运行"
    echo "创建虚拟环境: python -m venv .venv"
    echo "激活虚拟环境: source .venv/bin/activate (Linux/Mac) 或 .venv\Scripts\activate (Windows)"
    echo
fi

# 检查依赖
echo "1. 检查依赖..."
if ! python -c "import fastapi" 2>/dev/null; then
    echo "   依赖未安装，正在安装..."
    pip install -r requirements.txt -q
    echo "   ✅ 依赖安装完成"
else
    echo "   ✅ 依赖已安装"
fi

echo
echo "2. 启动服务..."
echo "   访问地址: http://localhost:8000"
echo "   API文档: http://localhost:8000/docs"
echo "   按 Ctrl+C 停止服务"
echo
python main.py
