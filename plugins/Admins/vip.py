# =========================================================
# 📂 VIP
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

from pyrogram import Client, filters
from bot.db_funcs.core import db
from bot.decorators.admin import admin_filter


@Client.on_message(filters.command("addvip") & admin_filter)
async def addvip_cmd(client, message):
    if len(message.command) < 2:
        return await message.reply_text("Gunakan:\n`/addvip user_id hari`\n\nContoh:\n`/addvip 123456789 30`")
    try:
        user_id = int(message.command[1])
        days = int(message.command[2]) if len(message.command) > 2 else 30
    except ValueError:
        return await message.reply_text("❌ User ID / jumlah hari tidak valid.")
    expire_at = await db.add_vip(user_id, days)
    await message.reply_text(f"✅ VVIP berhasil ditambahkan.\n\nUser: `{user_id}`\nDurasi: `{days}` hari\nExpired: `{expire_at}` UTC")


@Client.on_message(filters.command("delvip") & admin_filter)
async def delvip_cmd(client, message):
    if len(message.command) < 2:
        return await message.reply_text("Gunakan:\n`/delvip user_id`")
    try:
        user_id = int(message.command[1])
    except ValueError:
        return await message.reply_text("❌ User ID tidak valid.")
    deleted = await db.del_vip(user_id)
    if deleted:
        await message.reply_text(f"✅ VVIP berhasil dihapus:\n`{user_id}`")
    else:
        await message.reply_text("❌ User tidak ada di daftar VVIP.")


@Client.on_message(filters.command("listvip") & admin_filter)
async def listvip_cmd(client, message):
    vips = await db.get_all_vips()
    if not vips:
        return await message.reply_text("❌ Belum ada user VVIP.")
    text = "**💎 Daftar VVIP:**\n\n"
    for i, vip in enumerate(vips, 1):
        text += f"{i}. `{vip.get('user_id')}`\nExpired: `{vip.get('expire_at')}` UTC\n\n"
    await message.reply_text(text)


@Client.on_message(filters.command("setvipfile") & admin_filter)
async def setvipfile_cmd(client, message):
    if len(message.command) < 3:
        return await message.reply_text("Gunakan:\n`/setvipfile kode on`\natau\n`/setvipfile kode off`")
    code = message.command[1]
    status = message.command[2].lower()
    if status not in ["on", "off"]:
        return await message.reply_text("Status harus `on` atau `off`.")
    file_data = await db.get_file(code)
    if not file_data:
        return await message.reply_text("❌ Kode file tidak ditemukan.")
    file_data["vip"] = status == "on"
    await db.save_file(code, file_data)
    await message.reply_text(f"✅ Status VIP file `{code}` diubah ke: `{'ON' if status == 'on' else 'OFF'}`")
