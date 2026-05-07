# =========================================================
# 📂 SETTINGS
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

from pyrogram import Client, filters
from bot.db_funcs.core import db
from bot.decorators.admin import admin_filter, owner_filter


@Client.on_message(filters.command("setdb") & owner_filter)
async def setdb_cmd(client, message):
    if len(message.command) < 2:
        return await message.reply_text("❌ **Format salah!**\n\nGunakan:\n`/setdb -100xxxxxxxxxx`")
    try:
        chat_id = int(message.command[1])
    except ValueError:
        return await message.reply_text("❌ **ID channel tidak valid.**")
    if not str(chat_id).startswith("-100"):
        return await message.reply_text("❌ **ID harus format `-100xxxxxxxxxx`.**")
    try:
        await db.set_db_channel(chat_id)
        await message.reply_text(
            f"📦 **Database Channel Berhasil Diset!**\n\n"
            f"🆔 **Channel ID:** `{chat_id}`\n"
            f"🤖 **Status:** Aktif\n\n"
            f"⚠️ Pastikan bot sudah admin di channel agar fitur berjalan normal."
        )
    except Exception as e:
        await message.reply_text(f"❌ **Gagal set database channel!**\n\nError:\n`{e}`")


@Client.on_message(filters.command("protect") & admin_filter)
async def protect_cmd(client, message):
    if len(message.command) < 2:
        status = await db.get_protect()
        return await message.reply_text(
            f"Mode protect saat ini: `{'ON' if status else 'OFF'}`\n\n"
            "Gunakan:\n`/protect on`\n`/protect off`"
        )
    arg = message.command[1].lower()
    if arg not in ["on", "off"]:
        return await message.reply_text("Gunakan:\n`/protect on`\natau\n`/protect off`")
    await db.set_protect(arg == "on")
    await message.reply_text(f"✅ Protect berhasil diubah ke: `{'ON' if arg == 'on' else 'OFF'}`")
