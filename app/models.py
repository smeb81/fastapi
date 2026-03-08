"""
数据模型 - 定义请求和响应的数据结构
"""
from pydantic import BaseModel, Field, field_validator, EmailStr
from typing import Optional
import re


class LoginRequest(BaseModel):
    """登录请求模型"""
    username: str = Field(..., min_length=1, max_length=50, description="用户名")
    password: str = Field(..., min_length=6, max_length=128, description="密码")

    @field_validator('username')
    @classmethod
    def validate_username(cls, v: str) -> str:
        """验证用户名格式"""
        v = v.strip()
        if not v:
            raise ValueError("用户名不能为空或仅包含空格")
        # 只允许字母、数字、下划线
        if not re.match(r'^[\w]+$', v):
            raise ValueError("用户名只能包含字母、数字和下划线")
        return v

    @field_validator('password')
    @classmethod
    def validate_password(cls, v: str) -> str:
        """验证密码格式"""
        if not v or v.isspace():
            raise ValueError("密码不能为空或仅包含空格")
        return v


class RegisterRequest(BaseModel):
    """注册请求模型"""
    username: str = Field(..., min_length=1, max_length=50, description="用户名")
    password: str = Field(..., min_length=6, max_length=128, description="密码")
    email: EmailStr = Field(..., max_length=100, description="邮箱地址")

    @field_validator('username')
    @classmethod
    def validate_username(cls, v: str) -> str:
        """验证用户名格式"""
        v = v.strip()
        if not v:
            raise ValueError("用户名不能为空或仅包含空格")
        if not re.match(r'^[\w]+$', v):
            raise ValueError("用户名只能包含字母、数字和下划线")
        return v

    @field_validator('password')
    @classmethod
    def validate_password(cls, v: str) -> str:
        """验证密码强度"""
        if not v or v.isspace():
            raise ValueError("密码不能为空或仅包含空格")

        # 检查密码复杂度：至少包含字母和数字
        has_letter = bool(re.search(r'[a-zA-Z]', v))
        has_digit = bool(re.search(r'\d', v))

        if not (has_letter and has_digit):
            raise ValueError("密码必须同时包含字母和数字")

        return v


class LoginResponse(BaseModel):
    """登录响应模型"""
    access_token: str = Field(..., description="访问令牌")
    token_type: str = Field(default="bearer", description="令牌类型")
    username: str = Field(..., description="用户名")
    message: str = Field(default="登录成功", description="响应消息")


class RegisterResponse(BaseModel):
    """注册响应模型"""
    username: str = Field(..., description="用户名")
    email: str = Field(..., description="邮箱地址")
    message: str = Field(default="注册成功", description="响应消息")


class ErrorResponse(BaseModel):
    """错误响应模型"""
    detail: str = Field(..., description="错误详情")
    error_code: Optional[str] = Field(None, description="错误代码")