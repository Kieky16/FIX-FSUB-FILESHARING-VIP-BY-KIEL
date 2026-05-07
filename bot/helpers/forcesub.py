# =========================================================
# 📂 FORCESUB
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

import asyncio
import json
import urllib.parse
import urllib.request
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from bot.db_funcs.core import db
from config import BOT_TOKEN, FORCE_SUB_TEXT


async def bot_api_get_chat_member(chat_id: int, user_id: int):
    def request():
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/getChatMember"
        data = urllib.parse.urlencode({"chat_id": chat_id, "user_id": user_id}).encode()
        req = urllib.request.Request(url, data=data)
        with urllib.request.urlopen(req, timeout=10) as response:
            return json.loads(response.read().decode())
    return await asyncio.to_thread(request)


async def check_user_force_sub(client, user_id: int):
    subs = await db.get_force_subs()
    if not subs:
        return []

    not_joined = []
    for sub in subs:
        chat_id = sub["chat_id"]
        try:
            result = await bot_api_get_chat_member(chat_id, user_id)
            if not result.get("ok"):
                not_joined.append(sub)
                continue
            status = result["result"]["status"]
            if status not in ["member", "administrator", "creator"]:
                not_joined.append(sub)
        except Exception as e:
            print(f"FORCE SUB BOT API ERROR | chat_id={chat_id} | user_id={user_id} | error={e}")
            not_joined.append(sub)
    return not_joined


async def get_force_sub_buttons(client, not_joined):
    buttons = []
    for sub in not_joined:
        chat_id = sub["chat_id"]
        title = sub.get("title", "Channel")
        link = sub.get("link")

        if not link:
            try:
                chat = await client.get_chat(chat_id)
                title = chat.title or title
                if chat.username:
                    link = f"https://t.me/{chat.username}"
                else:
                    invite = await client.create_chat_invite_link(chat_id)
                    link = invite.invite_link
            except Exception:
                cid = str(chat_id)[4:]
                link = f"https://t.me/c/{cid}/1"

        buttons.append([InlineKeyboardButton(text=f"Join {title}", url=link)])

    buttons.append([InlineKeyboardButton(text="✅ Saya Sudah Join", callback_data="check_force_sub")])
    return InlineKeyboardMarkup(buttons)


async def send_force_sub_message(client, message):
    user = message.from_user
    name = user.first_name or user.username or "Pengguna"
    not_joined = await check_user_force_sub(client, user.id)
    if not_joined:
        buttons = await get_force_sub_buttons(client, not_joined)
        await message.reply_text(FORCE_SUB_TEXT.format(name=name), reply_markup=buttons)
        return False
    return True


def force_sub_required(func):
    async def wrapper(client, message):
        if not message.from_user:
            return
        allowed = await send_force_sub_message(client, message)
        if not allowed:
            return
        return await func(client, message)
    return wrapper
