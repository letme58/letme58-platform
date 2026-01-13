#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""初始化管理员用户"""
import asyncio
from passlib.context import CryptContext
from sqlalchemy import text
from nanoid import generate
from app.database import engine

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

async def init_admin():
    """创建管理员用户"""
    password_hash = pwd_context.hash("admin123")
    user_id = generate(size=21)
    
    async with engine.begin() as conn:
        # 检查是否已存在admin用户
        result = await conn.execute(text("SELECT id FROM core_user WHERE username = 'admin'"))
        if result.fetchone():
            print("admin用户已存在，更新密码...")
            await conn.execute(text(
                "UPDATE core_user SET password = :password WHERE username = 'admin'"
            ), {"password": password_hash})
        else:
            print("创建admin用户...")
            await conn.execute(text("""
                INSERT INTO core_user (id, username, password, name, is_superuser, is_active, user_status, is_deleted, sys_create_datetime, sys_update_datetime)
                VALUES (:id, 'admin', :password, '超级管理员', 1, 1, 1, 0, NOW(), NOW())
            """), {"id": user_id, "password": password_hash})
        print("完成！用户名: admin, 密码: admin123")

if __name__ == "__main__":
    asyncio.run(init_admin())