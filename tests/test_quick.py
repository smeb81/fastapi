"""快速功能测试脚本"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_api():
    print("=" * 60)
    print("FastAPI 登录接口快速测试")
    print("=" * 60)
    
    # 测试1：健康检查
    print("\n1. 测试健康检查接口...")
    try:
        response = requests.get(f"{BASE_URL}/api/v1/health")
        print(f"   状态码: {response.status_code}")
        print(f"   响应: {response.json()}")
    except Exception as e:
        print(f"   ❌ 错误: {e}")
        print("   提示: 请先启动服务 (python main.py)")
        return
    
    # 测试2：登录成功
    print("\n2. 测试登录（正确密码）...")
    response = requests.post(
        f"{BASE_URL}/api/v1/login",
        json={"username": "admin", "password": "admin123"}
    )
    print(f"   状态码: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ 登录成功")
        print(f"   Token: {data['access_token'][:50]}...")
    else:
        print(f"   ❌ 登录失败: {response.json()}")
    
    # 测试3：登录失败
    print("\n3. 测试登录（错误密码）...")
    response = requests.post(
        f"{BASE_URL}/api/v1/login",
        json={"username": "admin", "password": "wrongpassword"}
    )
    print(f"   状态码: {response.status_code}")
    print(f"   响应: {response.json()['detail']}")
    
    # 测试4：注册新用户
    print("\n4. 测试用户注册...")
    response = requests.post(
        f"{BASE_URL}/api/v1/register",
        json={
            "username": "testuser123",
            "password": "test123456",
            "email": "test@example.com"
        }
    )
    print(f"   状态码: {response.status_code}")
    if response.status_code == 201:
        print(f"   ✅ 注册成功: {response.json()}")
    else:
        print(f"   响应: {response.json()}")
    
    print("\n" + "=" * 60)
    print("测试完成！")
    print("=" * 60)

if __name__ == "__main__":
    test_api()
