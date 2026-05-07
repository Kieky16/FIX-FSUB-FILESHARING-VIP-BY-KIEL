# =========================================================
# 📂 BROADCAST
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

from pyrogram import Client, filters
from bot.db_funcs.core import db
from bot.decorators.admin import admin_filter


@Client.on_message(filters.command("broadcast") & admin_filter)
async def broadcast_cmd(client, message):
    if not message.reply_to_message:
        return await message.reply_text("Reply pesan lalu ketik:\n`/broadcast`")

    users = await db.get_all_users()
    sent = 0
    failed = 0
    status = await message.reply_text("📣 Broadcast dimulai...")

    for user_id in users:
        try:
            await message.reply_to_message.copy(user_id)
            sent += 1
        except Exception:
            failed += 1

    await status.edit_text(f"✅ Broadcast selesai.\n\nTerkirim: `{sent}`\nGagal: `{failed}`")
