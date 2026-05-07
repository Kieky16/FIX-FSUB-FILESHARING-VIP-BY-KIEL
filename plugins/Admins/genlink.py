# =========================================================
# 📂 GENLINK
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from bot.db_funcs.core import db
from bot.decorators.admin import admin_filter
from bot.helpers.post_parser import parse_post
from bot.utils.codec import encode_data
from config import BOT_USERNAME


genlink_states = {}


@Client.on_message(filters.command("genlink") & admin_filter)
async def genlink_cmd(client, message):
    db_channel = await db.get_db_channel()
    if not db_channel:
        return await message.reply_text("❌ Channel database belum diset.\n\nGunakan:\n`/setdb -100xxxxxxxxxx`")
    genlink_states[message.from_user.id] = True
    await message.reply_text("Silahkan Teruskan Pesan/File dari Channel Database.\n\natau Kirim Link Postingan dari Channel Database")


@Client.on_message(filters.private & admin_filter & ~filters.command(["start", "batch", "genlink", "get"]))
async def genlink_input_handler(client, message):
    user_id = message.from_user.id
    if user_id not in genlink_states:
        return

    db_channel = await db.get_db_channel()
    chat_id, msg_id = await parse_post(client, message)
    if not chat_id or not msg_id:
        return await message.reply_text("❌ Tidak bisa membaca pesan/link.\n\nKirim forward dari channel database atau link postingan yang valid.")
    if chat_id != db_channel:
        genlink_states.pop(user_id, None)
        return await message.reply_text("❌ Harus dari channel database.")

    data = f"get-{msg_id}-{msg_id}"
    code = encode_data(data)
    link = f"https://t.me/{BOT_USERNAME}?start={code}"
    await db.save_file(code, {"code": code, "title": f"File {msg_id}", "type": "single", "start": msg_id, "end": msg_id, "vip": False})
    genlink_states.pop(user_id, None)
    await message.reply_text(
        f"Link Sharing File Berhasil Di Buat:\n\n{link}",
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔗 Bagikan Tautan", url=f"https://t.me/share/url?url={link}")]])
    )
