# =========================================================
# 📂 START
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from bot.db_funcs.core import db
from bot.helpers.forcesub import check_user_force_sub, get_force_sub_buttons
from plugins.Admins.menu import admin_menu
from plugins.Users.content import send_file_by_code


@Client.on_message(filters.private & filters.command("start"))
async def start_cmd(client, message):
    user = message.from_user
    if not user:
        return

    name = user.first_name or user.username or "Pengguna"
    await db.add_user(user.id)

    if await db.is_admin(user.id) and len(message.command) == 1:
        return await message.reply_text(
            "👑 **Menu Admin Bot**\n\nSilakan pilih command di bawah ini:",
            reply_markup=admin_menu(),
        )

    not_joined = await check_user_force_sub(client, user.id)
    if not_joined:
        buttons = await get_force_sub_buttons(client, not_joined)
        return await message.reply_text(
            f"**Hallo {name}**\n\nAnda harus bergabung channel / group terlebih dahulu untuk melihat file yang saya bagikan.\n\nSilahkan klik semua button / tombol di bawah ini :",
            reply_markup=buttons,
        )

    if len(message.command) > 1:
        return await send_file_by_code(client, message, message.command[1])

    buttons = InlineKeyboardMarkup([
        [InlineKeyboardButton("📂 Koleksi Konten", callback_data="open_get_menu")],
        [InlineKeyboardButton("💎 VVIP", callback_data="vip_info")],
    ])
    await message.reply_text(
        f"**Hallo {name}**\n\nSelamat datang di bot ini, terimakasih sudah bergabung ke dalam channel atau grup.\n\nUntuk mendapatkan content dari bot ini silahkan klik button di bawah ini",
        reply_markup=buttons,
    )
