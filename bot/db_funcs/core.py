# =========================================================
# 📂 CORE
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

"""
========================================================
 DATABASE CORE
========================================================
 Semua fungsi database MongoDB:
 - Users
 - Admins
 - Force Subscribe
 - Files
 - VIP
 - Settings
========================================================
"""

from datetime import datetime, timedelta
from motor.motor_asyncio import AsyncIOMotorClient
from config import MONGO_URI, DB_NAME, OWNER_ID


class Database:
    def __init__(self):
        self.client = AsyncIOMotorClient(MONGO_URI)
        self.db = self.client[DB_NAME]

        self.settings = self.db.settings
        self.users = self.db.users
        self.admins = self.db.admins
        self.force_subs = self.db.force_subs
        self.files = self.db.files
        self.batches = self.db.batches
        self.vips = self.db.vips
        self.payments = self.db.payments

    # ================= USERS =================
    async def add_user(self, user_id: int):
        await self.users.update_one(
            {"user_id": int(user_id)},
            {"$set": {"user_id": int(user_id), "updated_at": datetime.utcnow()},
             "$setOnInsert": {"created_at": datetime.utcnow()}},
            upsert=True,
        )

    async def total_users(self):
        return await self.users.count_documents({})

    async def get_all_users(self):
        users = []
        async for user in self.users.find({}):
            users.append(user["user_id"])
        return users

    # ================= ADMINS =================
    async def is_admin(self, user_id: int):
        if int(user_id) == OWNER_ID:
            return True
        return await self.admins.find_one({"user_id": int(user_id)}) is not None

    async def add_admin(self, user_id: int):
        await self.admins.update_one(
            {"user_id": int(user_id)},
            {"$set": {"user_id": int(user_id), "updated_at": datetime.utcnow()}},
            upsert=True,
        )

    async def del_admin(self, user_id: int):
        await self.admins.delete_one({"user_id": int(user_id)})

    async def get_admins(self):
        admins = [OWNER_ID]
        async for admin in self.admins.find({}):
            uid = admin.get("user_id")
            if uid and uid not in admins:
                admins.append(uid)
        return admins

    # ================= SETTINGS =================
    async def set_setting(self, key: str, value):
        await self.settings.update_one(
            {"key": key},
            {"$set": {"value": value, "updated_at": datetime.utcnow()}},
            upsert=True,
        )

    async def get_setting(self, key: str, default=None):
        data = await self.settings.find_one({"key": key})
        return data["value"] if data else default

    async def set_db_channel(self, chat_id: int):
        await self.set_setting("db_channel", int(chat_id))

    async def get_db_channel(self):
        return await self.get_setting("db_channel")

    async def set_protect(self, status: bool):
        await self.set_setting("protect", bool(status))

    async def get_protect(self):
        return await self.get_setting("protect", False)

    # ================= FORCE SUB =================
    async def add_force_sub(self, chat_id: int, title: str, link: str = None):
        await self.force_subs.update_one(
            {"chat_id": int(chat_id)},
            {"$set": {
                "chat_id": int(chat_id),
                "title": title,
                "link": link,
                "updated_at": datetime.utcnow(),
            }},
            upsert=True,
        )

    async def del_force_sub(self, chat_id: int):
        result = await self.force_subs.delete_one({"chat_id": int(chat_id)})
        return result.deleted_count > 0

    async def get_force_subs(self):
        subs = []
        async for sub in self.force_subs.find({}).sort("chat_id", 1):
            subs.append(sub)
        return subs

    async def force_sub_exists(self, chat_id: int):
        return await self.force_subs.find_one({"chat_id": int(chat_id)}) is not None

    # ================= FILES / BATCH =================
    async def save_file(self, code: str, data: dict):
        clean_data = dict(data)
        clean_data.pop("_id", None)
        clean_data["code"] = code
        clean_data["updated_at"] = datetime.utcnow()

        await self.files.update_one(
            {"code": code},
            {"$set": clean_data, "$setOnInsert": {"created_at": datetime.utcnow()}},
            upsert=True,
        )

    async def get_file(self, code: str):
        return await self.files.find_one({"code": code})

    async def get_all_files(self):
        files = []
        async for file in self.files.find({}).sort("created_at", -1):
            files.append(file)
        return files

    # ================= VIP =================
    async def add_vip(self, user_id: int, days: int = 30):
        user_id = int(user_id)
        days = int(days)
        now = datetime.utcnow()
        current = await self.vips.find_one({"user_id": user_id})
        base_time = current.get("expire_at") if current and current.get("expire_at") and current.get("expire_at") > now else now
        expire_at = base_time + timedelta(days=days)

        await self.vips.update_one(
            {"user_id": user_id},
            {"$set": {
                "user_id": user_id,
                "expire_at": expire_at,
                "updated_at": now,
            }, "$setOnInsert": {"created_at": now}},
            upsert=True,
        )
        return expire_at

    async def del_vip(self, user_id: int):
        result = await self.vips.delete_one({"user_id": int(user_id)})
        return result.deleted_count > 0

    async def is_vip(self, user_id: int):
        user_id = int(user_id)
        data = await self.vips.find_one({"user_id": user_id})
        if not data:
            return False

        expire_at = data.get("expire_at")
        if not expire_at or expire_at <= datetime.utcnow():
            await self.vips.delete_one({"user_id": user_id})
            return False
        return True

    async def get_vip(self, user_id: int):
        return await self.vips.find_one({"user_id": int(user_id)})

    async def get_all_vips(self):
        vips = []
        async for vip in self.vips.find({}).sort("expire_at", 1):
            vips.append(vip)
        return vips


db = Database()
