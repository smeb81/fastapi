# FastAPI 用户登录接口

完整的用户登录认证系统，包含JWT token生成、密码验证和异常处理。

## 功能特性

### 安全特性
- ✅ JWT 密钥使用环境变量配置
- ✅ 登录失败次数限制（5次/15分钟）
- ✅ 密码强度验证（必须包含字母和数字）
- ✅ 输入长度限制和格式验证
- ✅ 使用 timezone-aware datetime
- ✅ CORS 配置
- ✅ 完整的异常处理和日志记录

### API 功能
- 用户登录（POST /api/v1/login）
- 用户注册（POST /api/v1/register）
- 健康检查（GET /api/v1/health）

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env` 并修改配置：

```bash
cp .env.example .env
```

编辑 `.env` 文件，设置强密钥：

```env
SECRET_KEY=your-super-secret-key-at-least-32-characters-long
ACCESS_TOKEN_EXPIRE_MINUTES=30
LOG_LEVEL=INFO
```

### 3. 运行服务

```bash
python main.py
```

或使用 uvicorn：

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 4. 访问 API 文档

启动服务后访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 测试账号

| 用户名 | 密码 | 说明 |
|--------|------|------|
| admin | admin123 | 管理员账号 |
| user1 | password123 | 普通用户 |

## API 接口

### POST /api/v1/login

**请求示例：**

```json
{
  "username": "admin",
  "password": "admin123"
}
```

**成功响应（200）：**

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "username": "admin",
  "message": "登录成功"
}
```

**错误响应（401）：**

```json
{
  "detail": "用户名或密码错误"
}
```

## 使用curl测试

```bash
curl -X POST "http://localhost:8000/api/v1/login" \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

## 项目结构

```
d:\claude\code\
├── main.py          # FastAPI主应用
├── models.py        # Pydantic数据模型
├── auth.py          # JWT认证函数
├── config.py        # 配置文件
├── requirements.txt # 依赖包
├── .env.example     # 环境变量示例
├── test_login.py    # 单元测试
├── conftest.py      # pytest配置
├── API.md           # API文档
└── README.md        # 使用说明
```

## 参数验证规则

### 登录
- **username**: 1-50字符，只能包含字母、数字、下划线
- **password**: 6-128字符

### 注册
- **username**: 1-50字符，只能包含字母、数字、下划线
- **password**: 6-128字符，必须包含字母和数字
- **email**: 有效的邮箱格式，最大100字符

## 安全配置

### 登录失败限制
- 最大失败次数：5次
- 锁定时间：15分钟
- 超过限制后返回 429 状态码

### Token 配置
- 默认过期时间：30分钟
- 算法：HS256
- 可通过环境变量配置

## 错误处理

系统提供完整的错误响应：

```json
{
  "detail": "错误描述",
  "error_code": "错误代码"
}
```

常见错误码：
- `HTTP_400`: 请求参数错误
- `HTTP_401`: 认证失败
- `HTTP_409`: 资源冲突（用户已存在）
- `HTTP_429`: 请求过多
- `HTTP_500`: 服务器内部错误

## 运行测试

```bash
# 运行所有测试
pytest test_login.py -v

# 生成覆盖率报告
pytest test_login.py --cov=. --cov-report=html
```

## 生产环境部署建议

1. **使用真实数据库**：替换 `fake_users_db` 为 PostgreSQL/MySQL
2. **配置 HTTPS**：使用 SSL/TLS 证书
3. **使用密钥管理服务**：如 AWS Secrets Manager、HashiCorp Vault
4. **添加速率限制**：使用 slowapi 或 nginx
5. **监控和告警**：集成 Prometheus、Grafana
6. **使用 Redis**：存储登录失败记录和会话