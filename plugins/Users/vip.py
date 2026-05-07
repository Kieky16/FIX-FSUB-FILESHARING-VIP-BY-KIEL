# =========================================================
# 📂 VIP
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from bot.db_funcs.core import db
from config import PAYMENT_TEXT, QRIS_IMAGE, ADMIN_USERNAME


async def send_vip_info(target, user_id: int):
    is_vip = await db.is_vip(user_id)
    data = await db.get_vip(user_id)
    if is_vip and data:
        return await target.reply_text(f"💎 **Status VVIP Aktif**\n\nExpired: `{data.get('expire_at')}` UTC")

    text = (
        "💎 **Akses VVIP**\n\n"
        "Status kamu: `Belum VVIP`\n\n"
        f"{PAYMENT_TEXT}\n\n"
        "Setelah transfer, hubungi admin untuk aktivasi."
    )

    buttons = None
    if ADMIN_USERNAME:
        buttons = InlineKeyboardMarkup([[InlineKeyboardButton("📩 Hubungi Admin", url=f"https://t.me/{ADMIN_USERNAME}")]])

    if QRIS_IMAGE:
        try:
            return await target.reply_photo(QRIS_IMAGE, caption=text, reply_markup=buttons)
        except Exception:
            pass

    await target.reply_text(text, reply_markup=buttons)


@Client.on_message(filters.private & filters.command(["vip", "myvip"]))
async def vip_cmd(client, message):
    await send_vip_info(message, message.from_user.id)


@Client.on_callback_query(filters.regex("^vip_info$"))
async def vip_info_callback(client, callback_query):
    await callback_query.answer()
    await send_vip_info(callback_query.message, callback_query.from_user.id)
