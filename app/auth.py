"""
认证模块 - 处理JWT token生成和验证、密码哈希
"""
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict
from jose import JWTError, jwt
import hashlib
import logging

# 配置日志
logger = logging.getLogger(__name__)


def create_access_token(data: dict, secret_key: str, algorithm: str = "HS256",
                       expires_delta: Optional[timedelta] = None) -> str:
    """
    创建JWT访问令牌

    Args:
        data: 要编码到token中的数据
        secret_key: JWT密钥
        algorithm: 加密算法
        expires_delta: token过期时间增量

    Returns:
        str: 编码后的JWT token

    Raises:
        Exception: token生成失败时抛出异常
    """
    try:
        to_encode = data.copy()

        # 使用 timezone-aware datetime
        if expires_delta:
            expire = datetime.now(timezone.utc) + expires_delta
        else:
            expire = datetime.now(timezone.utc) + timedelta(minutes=30)

        to_encode.update({
            "exp": expire,
            "iat": datetime.now(timezone.utc)  # 签发时间
        })

        encoded_jwt = jwt.encode(to_encode, secret_key, algorithm=algorithm)

        logger.info(f"Token created for user: {data.get('sub', 'unknown')}")
        return encoded_jwt

    except Exception as e:
        logger.error(f"Failed to create access token: {str(e)}")
        raise Exception("Token生成失败")


def verify_token(token: str, secret_key: str, algorithm: str = "HS256") -> Optional[Dict]:
    """
    验证JWT token

    Args:
        token: JWT token字符串
        secret_key: JWT密钥
        algorithm: 加密算法

    Returns:
        Optional[Dict]: 解码后的token数据，验证失败返回None
    """
    try:
        payload = jwt.decode(token, secret_key, algorithms=[algorithm])
        return payload
    except jwt.ExpiredSignatureError:
        logger.warning("Token has expired")
        return None
    except jwt.InvalidTokenError as e:
        logger.warning(f"Invalid token: {str(e)}")
        return None
    except Exception as e:
        logger.error(f"Token verification error: {str(e)}")
        return None


def hash_password(password: str) -> str:
    """
    密码哈希（使用SHA256）

    注意：这是简化版本，生产环境建议使用 bcrypt 或 argon2

    Args:
        password: 明文密码

    Returns:
        str: 哈希后的密码
    """
    # 添加盐值以增强安全性
    salt = "fastapi_login_salt_2026"
    salted_password = salt + password
    return hashlib.sha256(salted_password.encode()).hexdigest()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    验证密码

    Args:
        plain_password: 明文密码
        hashed_password: 哈希后的密码

    Returns:
        bool: 密码是否匹配
    """
    return hash_password(plain_password) == hashed_password