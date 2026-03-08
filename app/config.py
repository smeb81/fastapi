"""
配置文件 - 管理应用程序配置和环境变量
"""
import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """应用程序配置类"""

    # JWT 配置
    SECRET_KEY: str = os.getenv("SECRET_KEY", "")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

    # 安全配置
    MAX_LOGIN_ATTEMPTS: int = 5  # 最大登录失败次数
    LOGIN_ATTEMPT_WINDOW: int = 900  # 登录失败窗口期（秒），15分钟

    # 输入限制
    MAX_USERNAME_LENGTH: int = 50
    MIN_PASSWORD_LENGTH: int = 6
    MAX_PASSWORD_LENGTH: int = 128
    MAX_EMAIL_LENGTH: int = 100

    # CORS 配置
    CORS_ORIGINS: list = ["http://localhost:3000", "http://localhost:8080"]

    # 日志配置
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    class Config:
        env_file = ".env"
        case_sensitive = True

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # 验证 SECRET_KEY 必须设置
        if not self.SECRET_KEY:
            raise ValueError("SECRET_KEY environment variable must be set")


# 创建全局配置实例
settings = Settings()