# FastAPI 登录接口 API 文档

## 1. 接口概述

本文档描述了 FastAPI 用户登录认证系统的所有 API 接口。

**基础URL**: `http://localhost:8000`

**认证方式**: JWT Bearer Token

---

## 2. 用户登录接口

### 2.1 接口信息

- **接口路径**: `/api/v1/login`
- **请求方法**: `POST`
- **Content-Type**: `application/json`
- **接口说明**: 用户登录认证，验证用户名和密码，返回JWT访问令牌

### 2.2 请求参数

| 参数名 | 类型 | 必填 | 说明 | 示例值 |
|--------|------|------|------|--------|
| username | string | 是 | 用户名，1-50字符，只能包含字母、数字、下划线 | "admin" |
| password | string | 是 | 密码，6-128字符 | "admin123" |

**请求示例**:

```json
{
  "username": "admin",
  "password": "admin123"
}
```

### 2.3 响应参数

**成功响应 (200 OK)**:

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "username": "admin",
  "message": "登录成功"
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| access_token | string | JWT访问令牌，用于后续API调用 |
| token_type | string | 令牌类型，固定为"bearer" |
| username | string | 用户名 |
| message | string | 响应消息 |

**错误响应**:

| HTTP状态码 | 说明 | 响应示例 |
|-----------|------|----------|
| 401 | 用户名或密码错误 | `{"detail": "用户名或密码错误"}` |
| 422 | 参数验证失败 | `{"detail": [{"loc": ["body", "username"], "msg": "field required"}]}` |
| 429 | 登录尝试次数过多 | `{"detail": "登录失败次数过多，请在15分钟后重试"}` |
| 500 | 服务器内部错误 | `{"detail": "服务器内部错误，请稍后重试"}` |

### 2.4 调用示例

**cURL**:

```bash
curl -X POST "http://localhost:8000/api/v1/login" \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

**Python**:

```python
import requests

url = "http://localhost:8000/api/v1/login"
data = {
    "username": "admin",
    "password": "admin123"
}

response = requests.post(url, json=data)
if response.status_code == 200:
    result = response.json()
    token = result["access_token"]
    print(f"登录成功！Token: {token}")
else:
    print(f"登录失败: {response.json()}")
```

**JavaScript**:

```javascript
fetch("http://localhost:8000/api/v1/login", {
  method: "POST",
  headers: {
    "Content-Type": "application/json"
  },
  body: JSON.stringify({
    username: "admin",
    password: "admin123"
  })
})
.then(response => response.json())
.then(data => {
  if (data.access_token) {
    console.log("登录成功！Token:", data.access_token);
    localStorage.setItem("token", data.access_token);
  }
})
.catch(error => console.error("错误:", error));
```

---

## 3. 用户注册接口

### 3.1 接口信息

- **接口路径**: `/api/v1/register`
- **请求方法**: `POST`
- **Content-Type**: `application/json`
- **接口说明**: 用户注册，创建新用户账号

### 3.2 请求参数

| 参数名 | 类型 | 必填 | 说明 | 示例值 |
|--------|------|------|------|--------|
| username | string | 是 | 用户名，1-50字符，只能包含字母、数字、下划线 | "newuser" |
| password | string | 是 | 密码，6-128字符，必须包含字母和数字 | "password123" |
| email | string | 是 | 邮箱地址，有效的邮箱格式 | "user@example.com" |

**请求示例**:

```json
{
  "username": "newuser",
  "password": "password123",
  "email": "user@example.com"
}
```

### 3.3 响应参数

**成功响应 (201 Created)**:

```json
{
  "username": "newuser",
  "email": "user@example.com",
  "message": "注册成功"
}
```

**错误响应**:

| HTTP状态码 | 说明 | 响应示例 |
|-----------|------|----------|
| 409 | 用户名已存在 | `{"detail": "用户名已存在"}` |
| 409 | 邮箱已被使用 | `{"detail": "邮箱已被使用"}` |
| 422 | 参数验证失败 | `{"detail": "密码必须同时包含字母和数字"}` |
| 500 | 服务器内部错误 | `{"detail": "服务器内部错误，请稍后重试"}` |

### 3.4 调用示例

**cURL**:

```bash
curl -X POST "http://localhost:8000/api/v1/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "newuser",
    "password": "password123",
    "email": "user@example.com"
  }'
```

---

## 4. 健康检查接口

### 4.1 接口信息

- **接口路径**: `/api/v1/health`
- **请求方法**: `GET`
- **接口说明**: 检查服务健康状态

### 4.2 响应参数

**成功响应 (200 OK)**:

```json
{
  "status": "healthy",
  "timestamp": "2026-03-08T12:00:00.000000+00:00"
}
```

---

## 5. 错误码说明

| 错误码 | HTTP状态码 | 说明 | 解决方案 |
|--------|-----------|------|----------|
| HTTP_400 | 400 | 请求参数错误 | 检查请求参数格式和内容 |
| HTTP_401 | 401 | 认证失败 | 检查用户名和密码是否正确 |
| HTTP_409 | 409 | 资源冲突 | 用户名或邮箱已存在，请更换 |
| HTTP_422 | 422 | 参数验证失败 | 检查参数是否符合验证规则 |
| HTTP_429 | 429 | 请求过多 | 登录失败次数过多，请稍后重试 |
| HTTP_500 | 500 | 服务器内部错误 | 联系技术支持 |

---

## 6. 使用 Token 访问受保护接口

登录成功后，在后续请求中需要在 HTTP Header 中携带 Token：

```bash
curl -X GET "http://localhost:8000/api/protected" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Python 示例**:

```python
headers = {
    "Authorization": f"Bearer {token}"
}
response = requests.get("http://localhost:8000/api/protected", headers=headers)
```

---

## 7. 安全注意事项

1. **HTTPS**: 生产环境必须使用 HTTPS 协议
2. **密钥管理**: SECRET_KEY 必须使用环境变量配置，不要硬编码
3. **Token 存储**: 客户端应安全存储 Token，避免 XSS 攻击
4. **登录限制**: 系统限制 5 次/15分钟的登录失败次数
5. **密码强度**: 注册时密码必须包含字母和数字

---

## 8. 测试账号

| 用户名 | 密码 | 邮箱 |
|--------|------|------|
| admin | admin123 | admin@example.com |
| user1 | password123 | user1@example.com |

---

## 9. 更新日志

| 版本 | 日期 | 更新内容 |
|------|------|----------|
| v1.0.0 | 2026-03-08 | 初始版本，实现登录、注册功能 |