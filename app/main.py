"""
FastAPI 用户登录接口
提供用户登录、注册功能，包含完整的参数校验、异常处理和安全机制
"""
from fastapi import FastAPI, HTTPException, status, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from datetime import datetime, timezone, timedelta
from typing import Dict
import logging
from collections import defaultdict

from app.models import (
    LoginRequest,
    LoginResponse,
    RegisterRequest,
    RegisterResponse,
    ErrorResponse
)
from app.auth import create_access_token, hash_password, verify_password
from app.config import settings

# 配置日志
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 创建FastAPI应用
app = FastAPI(
    title="用户认证API",
    description="提供用户登录和注册功能的RESTful API",
    version="1.0.0"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 模拟数据库（生产环境应使用真实数据库）
fake_users_db: Dict[str, dict] = {
    "admin": {
        "username": "admin",
        "password": hash_password("admin123"),  # 密码: admin123
        "email": "admin@example.com"
    },
    "user1": {
        "username": "user1",
        "password": hash_password("password123"),  # 密码: password123
        "email": "user1@example.com"
    }
}

# 登录失败记录（用于限制登录尝试）
login_attempts: Dict[str, list] = defaultdict(list)


def check_login_attempts(username: str) -> bool:
    """
    检查登录失败次数是否超限

    Args:
        username: 用户名

    Returns:
        bool: True表示可以继续尝试，False表示已被锁定
    """
    now = datetime.now(timezone.utc)
    cutoff_time = now - timedelta(seconds=settings.LOGIN_ATTEMPT_WINDOW)

    # 清理过期的失败记录
    login_attempts[username] = [
        attempt_time for attempt_time in login_attempts[username]
        if attempt_time > cutoff_time
    ]

    # 检查失败次数
    if len(login_attempts[username]) >= settings.MAX_LOGIN_ATTEMPTS:
        logger.warning(f"Login attempts exceeded for user: {username}")
        return False

    return True


def record_failed_login(username: str):
    """记录登录失败"""
    login_attempts[username].append(datetime.now(timezone.utc))


def clear_login_attempts(username: str):
    """清除登录失败记录"""
    if username in login_attempts:
        del login_attempts[username]


# 全局异常处理
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """处理HTTP异常"""
    logger.error(f"HTTP error: {exc.status_code} - {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "error_code": f"HTTP_{exc.status_code}"}
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """处理未捕获的异常"""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "detail": "服务器内部错误，请稍后重试",
            "error_code": "INTERNAL_SERVER_ERROR"
        }
    )


@app.get("/", tags=["根路径"])
async def root():
    """API根路径"""
    return {
        "message": "欢迎使用用户认证API",
        "version": "1.0.0",
        "endpoints": {
            "login": "/api/v1/login",
            "register": "/api/v1/register",
            "docs": "/docs"
        }
    }


@app.post(
    "/api/v1/login",
    response_model=LoginResponse,
    status_code=status.HTTP_200_OK,
    tags=["认证"],
    summary="用户登录",
    responses={
        200: {"description": "登录成功"},
        400: {"model": ErrorResponse, "description": "请求参数错误"},
        401: {"model": ErrorResponse, "description": "认证失败"},
        429: {"model": ErrorResponse, "description": "登录尝试次数过多"},
        500: {"model": ErrorResponse, "description": "服务器错误"}
    }
)
async def login(request: LoginRequest):
    """
    用户登录接口

    - **username**: 用户名（1-50字符，只能包含字母、数字、下划线）
    - **password**: 密码（6-128字符，必须包含字母和数字）

    返回JWT访问令牌
    """
    try:
        logger.info(f"Login attempt for user: {request.username}")

        # 检查登录失败次数
        if not check_login_attempts(request.username):
            remaining_time = settings.LOGIN_ATTEMPT_WINDOW // 60
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail=f"登录失败次数过多，请在{remaining_time}分钟后重试"
            )

        # 模拟数据库查询（添加异常处理）
        try:
            user = fake_users_db.get(request.username)
        except Exception as e:
            logger.error(f"Database query error: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="数据库查询失败，请稍后重试"
            )

        # 验证用户是否存在
        if not user:
            record_failed_login(request.username)
            logger.warning(f"User not found: {request.username}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="用户名或密码错误"
            )

        # 验证密码
        if not verify_password(request.password, user["password"]):
            record_failed_login(request.username)
            logger.warning(f"Invalid password for user: {request.username}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="用户名或密码错误"
            )

        # 清除登录失败记录
        clear_login_attempts(request.username)

        # 生成JWT token
        try:
            access_token = create_access_token(
                data={"sub": user["username"], "email": user.get("email")},
                secret_key=settings.SECRET_KEY,
                algorithm=settings.ALGORITHM,
                expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
            )
        except Exception as e:
            logger.error(f"Token generation error: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Token生成失败，请稍后重试"
            )

        logger.info(f"Login successful for user: {request.username}")

        return LoginResponse(
            access_token=access_token,
            token_type="bearer",
            username=user["username"],
            message="登录成功"
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error in login: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="服务器内部错误，请稍后重试"
        )


@app.post(
    "/api/v1/register",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["认证"],
    summary="用户注册",
    responses={
        201: {"description": "注册成功"},
        400: {"model": ErrorResponse, "description": "请求参数错误"},
        409: {"model": ErrorResponse, "description": "用户已存在"},
        500: {"model": ErrorResponse, "description": "服务器错误"}
    }
)
async def register(request: RegisterRequest):
    """
    用户注册接口

    - **username**: 用户名（1-50字符，只能包含字母、数字、下划线）
    - **password**: 密码（6-128字符，必须包含字母和数字）
    - **email**: 邮箱地址（有效的邮箱格式）

    注册成功后返回用户信息
    """
    try:
        logger.info(f"Registration attempt for user: {request.username}")

        # 检查用户是否已存在（添加数据库异常处理）
        try:
            if request.username in fake_users_db:
                logger.warning(f"User already exists: {request.username}")
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="用户名已存在"
                )

            # 检查邮箱是否已被使用
            for user in fake_users_db.values():
                if user.get("email") == request.email:
                    logger.warning(f"Email already in use: {request.email}")
                    raise HTTPException(
                        status_code=status.HTTP_409_CONFLICT,
                        detail="邮箱已被使用"
                    )
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Database query error: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="数据库查询失败，请稍后重试"
            )

        # 创建新用户（添加数据库异常处理）
        try:
            new_user = {
                "username": request.username,
                "password": hash_password(request.password),
                "email": request.email
            }
            fake_users_db[request.username] = new_user
        except Exception as e:
            logger.error(f"Database write error: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="用户创建失败，请稍后重试"
            )

        logger.info(f"Registration successful for user: {request.username}")

        return RegisterResponse(
            username=request.username,
            email=request.email,
            message="注册成功"
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error in register: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="服务器内部错误，请稍后重试"
        )


@app.get("/api/v1/health", tags=["健康检查"])
async def health_check():
    """健康检查接口"""
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


if __name__ == "__main__":
    import uvicorn
    logger.info("Starting FastAPI application...")
    uvicorn.run(app, host="0.0.0.0", port=8000)