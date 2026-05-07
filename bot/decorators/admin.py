# =========================================================
# 📂 ADMIN
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

from pyrogram import filters
from bot.db_funcs.core import db
from config import OWNER_ID


async def admin_filter_func(_, __, message):
    if not message.from_user:
        return False
    return await db.is_admin(message.from_user.id)


async def owner_filter_func(_, __, message):
    if not message.from_user:
        return False
    return message.from_user.id == OWNER_ID


admin_filter = filters.create(admin_filter_func)
owner_filter = filters.create(owner_filter_func)
