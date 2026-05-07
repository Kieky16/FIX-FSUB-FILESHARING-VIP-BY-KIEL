# =========================================================
# 📂 FORCE SUB CALLBACK
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

import asyncio
from pyrogram import Client, filters
from bot.helpers.forcesub import check_user_force_sub


@Client.on_callback_query(filters.regex("^check_force_sub$"))
async def check_force_sub_callback(client, callback_query):
    await asyncio.sleep(2)
    user = callback_query.from_user
    not_joined = await check_user_force_sub(client, user.id)

    if not_joined:
        return await callback_query.answer("Kamu belum bergabung ke semua channel/group.", show_alert=True)

    await callback_query.answer("Berhasil, kamu sudah bergabung.", show_alert=True)
    try:
        await callback_query.message.edit_text(
            "✅ **Berhasil!**\n\n"
            "Kamu sudah bergabung ke semua channel/group.\n\n"
            "Silakan klik /start atau buka ulang link file."
        )
    except Exception:
        pass
