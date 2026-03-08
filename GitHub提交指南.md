# GitHub 提交指南

## 📋 准备工作

### 1. 确保已安装 Git
```bash
git --version
```

### 2. 配置 Git 用户信息（首次使用）
```bash
git config --global user.name "你的用户名"
git config --global user.email "你的邮箱@example.com"
```

---

## 🚀 提交到 GitHub 的步骤

### 方式一：创建新仓库（推荐）

#### 步骤 1：在 GitHub 上创建新仓库
1. 访问 https://github.com/new
2. 填写仓库信息：
   - **Repository name**: `fastapi-login-api`（或其他名称）
   - **Description**: `FastAPI 用户登录接口 - 完整的认证系统`
   - **Public/Private**: 选择公开或私有
   - ⚠️ **不要**勾选 "Initialize this repository with a README"
3. 点击 "Create repository"

#### 步骤 2：初始化本地仓库并推送
```bash
# 进入项目目录
cd d:\claude\code

# 初始化 Git 仓库
git init

# 添加所有文件到暂存区
git add .

# 创建首次提交
git commit -m "Initial commit: FastAPI 用户登录接口完整项目"

# 添加远程仓库（替换为你的 GitHub 仓库地址）
git remote add origin https://github.com/你的用户名/fastapi-login-api.git

# 推送到 GitHub
git branch -M main
git push -u origin main
```

---

### 方式二：使用 GitHub CLI（更简单）

#### 安装 GitHub CLI
- Windows: 下载 https://cli.github.com/
- 或使用 winget: `winget install GitHub.cli`

#### 使用 gh 命令推送
```bash
# 进入项目目录
cd d:\claude\code

# 初始化 Git 仓库
git init
git add .
git commit -m "Initial commit: FastAPI 用户登录接口完整项目"

# 登录 GitHub（首次使用）
gh auth login

# 创建仓库并推送
gh repo create fastapi-login-api --public --source=. --push
```

---

## 📝 详细步骤（手动执行）

### 1. 初始化 Git 仓库
```bash
cd d:\claude\code
git init
```

### 2. 检查要提交的文件
```bash
git status
```

### 3. 添加文件到暂存区
```bash
# 添加所有文件
git add .

# 或者选择性添加
git add app/ tests/ docs/ scripts/
git add main.py README.md requirements.txt .env.example .gitignore
```

### 4. 创建提交
```bash
git commit -m "Initial commit: FastAPI 用户登录接口完整项目

- 实现用户登录和注册接口
- JWT 认证机制
- 完整的参数验证和异常处理
- 23个单元测试用例（覆盖率>85%）
- 完整的项目文档
"
```

### 5. 连接到 GitHub 远程仓库
```bash
# 替换为你的 GitHub 仓库地址
git remote add origin https://github.com/你的用户名/仓库名.git
```

### 6. 推送到 GitHub
```bash
# 首次推送
git branch -M main
git push -u origin main

# 后续推送
git push
```

---

## 🔐 认证方式

### 方式一：使用 Personal Access Token（推荐）

1. 生成 Token：
   - 访问 https://github.com/settings/tokens
   - 点击 "Generate new token (classic)"
   - 勾选 `repo` 权限
   - 生成并复制 Token

2. 推送时使用 Token：
   ```bash
   git push
   # Username: 你的GitHub用户名
   # Password: 粘贴你的Token（不是密码）
   ```

### 方式二：使用 SSH Key

1. 生成 SSH Key：
   ```bash
   ssh-keygen -t ed25519 -C "你的邮箱@example.com"
   ```

2. 添加到 GitHub：
   - 复制公钥内容：`cat ~/.ssh/id_ed25519.pub`
   - 访问 https://github.com/settings/keys
   - 点击 "New SSH key"，粘贴公钥

3. 使用 SSH URL：
   ```bash
   git remote set-url origin git@github.com:你的用户名/仓库名.git
   ```

---

## 📦 推荐的 .gitignore（已创建）

项目已包含 `.gitignore` 文件，会自动忽略：
- Python 缓存文件（`__pycache__/`）
- 虚拟环境（`.venv/`）
- 环境变量（`.env`）
- IDE 配置（`.vscode/`, `.idea/`）
- 测试覆盖率报告（`htmlcov/`）

---

## 🎯 一键执行脚本

创建 `git_push.sh` 脚本：

```bash
#!/bin/bash
echo "=== Git 提交到 GitHub ==="
echo

# 检查是否已初始化
if [ ! -d .git ]; then
    echo "初始化 Git 仓库..."
    git init
fi

# 添加文件
echo "添加文件到暂存区..."
git add .

# 显示状态
echo
echo "将要提交的文件："
git status --short

# 提交
echo
read -p "输入提交信息: " commit_msg
git commit -m "$commit_msg"

# 推送
echo
read -p "输入 GitHub 仓库地址 (https://github.com/用户名/仓库名.git): " repo_url

if [ -z "$(git remote)" ]; then
    git remote add origin "$repo_url"
fi

git branch -M main
git push -u origin main

echo
echo "✅ 推送完成！"
```

使用方式：
```bash
bash git_push.sh
```

---

## ⚠️ 注意事项

1. **不要提交敏感信息**
   - `.env` 文件已在 `.gitignore` 中
   - 确保不要提交密码、密钥等敏感信息

2. **首次推送可能需要认证**
   - 使用 Personal Access Token 或 SSH Key
   - 不要使用 GitHub 密码（已废弃）

3. **检查文件大小**
   - GitHub 单个文件限制 100MB
   - 仓库建议不超过 1GB

4. **分支管理**
   - 主分支使用 `main`（新标准）
   - 开发可以创建 `dev` 分支

---

## 📚 后续操作

### 更新代码
```bash
git add .
git commit -m "更新说明"
git push
```

### 创建新分支
```bash
git checkout -b dev
git push -u origin dev
```

### 查看提交历史
```bash
git log --oneline
```

---

## 🔗 推荐的仓库设置

在 GitHub 仓库页面设置：

1. **添加 Topics**：
   - `fastapi`
   - `jwt`
   - `authentication`
   - `python`
   - `rest-api`

2. **添加 Description**：
   ```
   FastAPI 用户登录接口 - 完整的认证系统，包含 JWT、参数验证、异常处理和完整测试
   ```

3. **启用 Issues** 和 **Discussions**（可选）

4. **添加 LICENSE**（可选）：
   - MIT License（推荐）

---

**准备好了吗？按照上面的步骤开始提交吧！** 🚀
