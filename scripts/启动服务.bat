@echo off
echo === FastAPI 用户登录接口 - 启动脚本 ===
echo.

echo 1. 检查依赖...
python -c "import fastapi" 2>/dev/null
if errorlevel 1 (
    echo    依赖未安装，正在安装...
    pip install -r requirements.txt -q
    echo    ✅ 依赖安装完成
) else (
    echo    ✅ 依赖已安装
)

echo.
echo 2. 启动服务...
echo    访问地址: http://localhost:8000
echo    API文档: http://localhost:8000/docs
echo    按 Ctrl+C 停止服务
echo.
python main.py
