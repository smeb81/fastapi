"""
快速启动脚本 - 用于测试 FastAPI 登录接口
"""
import subprocess
import sys
import os

def check_dependencies():
    """检查依赖是否已安装"""
    try:
        import fastapi
        import uvicorn
        import pydantic
        import jose
        import passlib
        print("✅ 所有依赖已安装")
        return True
    except ImportError as e:
        print(f"❌ 缺少依赖: {e}")
        print("\n请运行以下命令安装依赖:")
        print("pip install -r requirements.txt")
        return False

def check_env_file():
    """检查环境变量文件"""
    if not os.path.exists(".env"):
        print("⚠️  未找到 .env 文件")
        print("正在从 .env.example 创建 .env 文件...")
        if os.path.exists(".env.example"):
            with open(".env.example", "r", encoding="utf-8") as f:
                content = f.read()
            with open(".env", "w", encoding="utf-8") as f:
                f.write(content)
            print("✅ .env 文件已创建")
        else:
            print("❌ 未找到 .env.example 文件")
            return False
    else:
        print("✅ .env 文件存在")
    return True

def main():
    """主函数"""
    print("=" * 60)
    print("FastAPI 用户登录接口 - 快速启动")
    print("=" * 60)
    print()

    # 检查依赖
    if not check_dependencies():
        sys.exit(1)

    # 检查环境变量
    if not check_env_file():
        sys.exit(1)

    print()
    print("🚀 正在启动 FastAPI 服务...")
    print("📝 API 文档: http://localhost:8000/docs")
    print("📖 ReDoc: http://localhost:8000/redoc")
    print()
    print("测试账号:")
    print("  用户名: admin    密码: admin123")
    print("  用户名: user1    密码: password123")
    print()
    print("按 Ctrl+C 停止服务")
    print("=" * 60)
    print()

    # 启动服务
    try:
        subprocess.run([
            sys.executable, "-m", "uvicorn",
            "main:app",
            "--reload",
            "--host", "0.0.0.0",
            "--port", "8000"
        ])
    except KeyboardInterrupt:
        print("\n\n👋 服务已停止")

if __name__ == "__main__":
    main()