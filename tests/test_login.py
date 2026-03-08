"""
FastAPI登录接口单元测试
测试覆盖：注册、登录、token验证、异常场景
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app, fake_users_db, login_attempts
from app.auth import hash_password


@pytest.fixture
def client():
    """创建测试客户端"""
    return TestClient(app)


@pytest.fixture(autouse=True)
def reset_db():
    """每个测试前重置数据库和登录记录"""
    fake_users_db.clear()
    login_attempts.clear()
    # 添加测试用户
    fake_users_db["testuser"] = {
        "username": "testuser",
        "password": hash_password("test123456"),
        "email": "test@example.com"
    }
    yield
    fake_users_db.clear()
    login_attempts.clear()


class TestUserLogin:
    """用户登录测试类"""

    def test_login_success(self, client):
        """测试正确账号密码登录成功"""
        response = client.post(
            "/api/v1/login",
            json={
                "username": "testuser",
                "password": "test123456"
            }
        )

        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert data["username"] == "testuser"
        assert data["message"] == "登录成功"

    def test_login_user_not_exist(self, client):
        """测试账号不存在"""
        response = client.post(
            "/api/v1/login",
            json={
                "username": "nonexistent",
                "password": "somepassword"
            }
        )

        assert response.status_code == 401
        assert "用户名或密码错误" in response.json()["detail"]

    def test_login_wrong_password(self, client):
        """测试密码错误"""
        response = client.post(
            "/api/v1/login",
            json={
                "username": "testuser",
                "password": "wrongpassword"
            }
        )

        assert response.status_code == 401
        assert "用户名或密码错误" in response.json()["detail"]

    def test_login_missing_username(self, client):
        """测试缺少用户名参数"""
        response = client.post(
            "/api/v1/login",
            json={
                "password": "test123456"
            }
        )

        assert response.status_code == 422

    def test_login_missing_password(self, client):
        """测试缺少密码参数"""
        response = client.post(
            "/api/v1/login",
            json={
                "username": "testuser"
            }
        )

        assert response.status_code == 422

    def test_login_short_password(self, client):
        """测试密码过短"""
        response = client.post(
            "/api/v1/login",
            json={
                "username": "testuser",
                "password": "12345"  # 少于6个字符
            }
        )

        assert response.status_code == 422

    def test_login_too_many_attempts(self, client):
        """测试登录失败次数限制"""
        # 连续5次错误登录
        for _ in range(5):
            client.post(
                "/api/v1/login",
                json={
                    "username": "testuser",
                    "password": "wrongpassword"
                }
            )

        # 第6次应该被锁定
        response = client.post(
            "/api/v1/login",
            json={
                "username": "testuser",
                "password": "test123456"  # 即使密码正确也应该失败
            }
        )

        assert response.status_code == 429
        assert "登录失败次数过多" in response.json()["detail"]


class TestUserRegistration:
    """用户注册测试类"""

    def test_register_success(self, client):
        """测试正常注册成功"""
        response = client.post(
            "/api/v1/register",
            json={
                "username": "newuser",
                "password": "newpass123",
                "email": "newuser@example.com"
            }
        )

        assert response.status_code == 201
        data = response.json()
        assert data["username"] == "newuser"
        assert data["email"] == "newuser@example.com"
        assert data["message"] == "注册成功"
        assert "password" not in data  # 确保密码不在响应中

    def test_register_duplicate_username(self, client):
        """测试重复用户名注册失败"""
        response = client.post(
            "/api/v1/register",
            json={
                "username": "testuser",  # 已存在的用户
                "password": "newpass123",
                "email": "another@example.com"
            }
        )

        assert response.status_code == 409
        assert "用户名已存在" in response.json()["detail"]

    def test_register_duplicate_email(self, client):
        """测试重复邮箱注册失败"""
        response = client.post(
            "/api/v1/register",
            json={
                "username": "newuser",
                "password": "newpass123",
                "email": "test@example.com"  # 已存在的邮箱
            }
        )

        assert response.status_code == 409
        assert "邮箱已被使用" in response.json()["detail"]

    def test_register_invalid_email(self, client):
        """测试无效邮箱格式"""
        response = client.post(
            "/api/v1/register",
            json={
                "username": "newuser",
                "password": "newpass123",
                "email": "invalid-email"
            }
        )

        assert response.status_code == 422

    def test_register_short_password(self, client):
        """测试密码过短"""
        response = client.post(
            "/api/v1/register",
            json={
                "username": "newuser",
                "password": "12345",  # 少于6个字符
                "email": "newuser@example.com"
            }
        )

        assert response.status_code == 422

    def test_register_weak_password(self, client):
        """测试弱密码（只有字母或只有数字）"""
        response = client.post(
            "/api/v1/register",
            json={
                "username": "newuser",
                "password": "abcdefgh",  # 只有字母
                "email": "newuser@example.com"
            }
        )

        assert response.status_code == 422


class TestHealthCheck:
    """健康检查测试类"""

    def test_root_endpoint(self, client):
        """测试根路径"""
        response = client.get("/")

        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "欢迎使用用户认证API"
        assert data["version"] == "1.0.0"

    def test_health_check(self, client):
        """测试健康检查接口"""
        response = client.get("/api/v1/health")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "timestamp" in data


class TestEdgeCases:
    """边界情况测试类"""

    def test_login_case_sensitive_username(self, client):
        """测试用户名大小写敏感"""
        response = client.post(
            "/api/v1/login",
            json={
                "username": "TESTUSER",  # 大写
                "password": "test123456"
            }
        )

        # 应该失败，因为用户名大小写不匹配
        assert response.status_code == 401

    def test_login_after_successful_login_resets_attempts(self, client):
        """测试成功登录后重置失败次数"""
        # 先失败3次
        for _ in range(3):
            client.post(
                "/api/v1/login",
                json={
                    "username": "testuser",
                    "password": "wrongpassword"
                }
            )

        # 成功登录一次
        response = client.post(
            "/api/v1/login",
            json={
                "username": "testuser",
                "password": "test123456"
            }
        )
        assert response.status_code == 200

        # 再失败5次应该能触发锁定（说明计数器被重置了）
        for _ in range(5):
            client.post(
                "/api/v1/login",
                json={
                    "username": "testuser",
                    "password": "wrongpassword"
                }
            )

        response = client.post(
            "/api/v1/login",
            json={
                "username": "testuser",
                "password": "wrongpassword"
            }
        )
        assert response.status_code == 429


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])