# FastAPI 用户登录接口

完整的 FastAPI 用户登录认证系统，包含 JWT 认证、参数校验、异常处理和完整测试。

## 📁 项目结构

```
d:\claude\code\
├── app/                    # 应用核心代码
│   ├── __init__.py
│   ├── main.py            # FastAPI 主应用
│   ├── models.py          # Pydantic 数据模型
│   ├── auth.py            # JWT 认证和密码哈希
│   └── config.py          # 配置管理
│
├── tests/                  # 测试文件
│   ├── __init__.py
│   ├── test_login.py      # 单元测试（23个测试用例）
│   └── test_quick.py      # 快速功能测试
│
├── docs/                   # 文档
│   ├── README.md          # 项目说明
│   ├── API.md             # API 接口文档
│   ├── 快速开始.md        # 快速上手指南
│   ├── 使用指南.md        # 完整使用说明
│   └── PROJECT_SUMMARY.md # 项目总结
│
├── scripts/                # 脚本文件
│   ├── 启动服务.bat       # Windows 启动脚本
│   ├── 启动服务.sh        # Linux/Mac 启动脚本
│   └── start.py           # Python 启动脚本
│
├── main.py                 # 项目入口文件
├── requirements.txt        # 依赖包
├── .env                    # 环境变量
└── .env.example            # 环境变量示例
```

---

## 🚀 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 启动服务

**方式1（推荐）：**
```bash
python main.py
```

**方式2：使用脚本**
```bash
# Windows
scripts\启动服务.bat

# Linux/Mac
bash scripts/启动服务.sh
```

### 3. 访问 API 文档
```
http://localhost:8000/docs
```

---

## 🔑 测试账号

| 用户名 | 密码 |
|--------|------|
| admin | admin123 |
| user1 | password123 |

---

## 📡 API 接口

- **POST /api/v1/login** - 用户登录
- **POST /api/v1/register** - 用户注册
- **GET /api/v1/health** - 健康检查
- **GET /** - 根路径

详细文档请查看 [docs/API.md](docs/API.md)

---

## 🧪 运行测试

```bash
# 运行所有测试
pytest tests/test_login.py -v

# 生成覆盖率报告
pytest tests/test_login.py --cov=app --cov-report=html

# 快速功能测试
python tests/test_quick.py
```

---

## ✅ 功能特性

- ✅ JWT 认证
- ✅ 密码强度验证（字母+数字）
- ✅ 登录失败次数限制（5次/15分钟）
- ✅ 完整的异常处理和日志
- ✅ CORS 配置
- ✅ 参数格式验证
- ✅ 23个单元测试用例
- ✅ 测试覆盖率>85%

---

## 📚 文档

- [快速开始](docs/快速开始.md) - 快速上手指南
- [使用指南](docs/使用指南.md) - 完整使用说明
- [API文档](docs/API.md) - 详细的API接口文档
- [项目总结](docs/PROJECT_SUMMARY.md) - 项目统计信息

---

## ⚠️ 注意事项

1. **密码哈希**: 当前使用 SHA256（简化版），生产环境建议使用 bcrypt 或 argon2
2. **JWT密钥**: 生产环境请修改 `.env` 中的 `SECRET_KEY`
3. **数据库**: 当前使用内存字典，生产环境请使用真实数据库（PostgreSQL/MySQL）
4. **HTTPS**: 生产环境必须启用 HTTPS
5. **速率限制**: 建议添加 API 速率限制中间件

---

## 📊 技术栈

- **FastAPI** - 现代化的 Python Web 框架
- **Pydantic** - 数据验证和设置管理
- **python-jose** - JWT token 处理
- **pytest** - 测试框架
- **uvicorn** - ASGI 服务器

---

## 🔧 开发

```bash
# 开发模式启动（自动重载）
uvicorn app.main:app --reload

# 指定端口
uvicorn app.main:app --port 8080

# 允许外部访问
uvicorn app.main:app --host 0.0.0.0
```

---

**项目状态**: ✅ 已完成，可直接运行

**最后更新**: 2026-03-08
