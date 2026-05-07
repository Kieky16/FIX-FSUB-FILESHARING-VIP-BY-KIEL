# =========================================================
# 📂 BATCH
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

batch_states = {}


@Client.on_message(filters.command("batch") & admin_filter)
async def batch_cmd(client, message):
    db_channel = await db.get_db_channel()
    if not db_channel:
        return await message.reply_text("❌ Channel database belum diset.\n\nGunakan:\n`/setdb -100xxxxxxxxxx`")
    batch_states[message.from_user.id] = {"step": "first"}
    await message.reply_text(
        "Silahkan Teruskan Pesan/File Pertama dari Channel Database. (Forward with Quote)\n\n"
        "atau Kirim Link Postingan dari Channel Database"
    )


@Client.on_message(filters.private & admin_filter & ~filters.command(["start", "batch", "genlink", "get"]))
async def batch_input_handler(client, message):
    user_id = message.from_user.id
    if user_id not in batch_states:
        return

    db_channel = await db.get_db_channel()
    state = batch_states[user_id]
    chat_id, msg_id = await parse_post(client, message)

    if not chat_id or not msg_id:
        return await message.reply_text("❌ Tidak bisa membaca pesan/link.\n\nForward pesan/file dari channel database atau kirim link postingan yang valid.")
    if chat_id != db_channel:
        batch_states.pop(user_id, None)
        return await message.reply_text("❌ Pesan/link harus berasal dari channel database yang sudah diset.")

    if state["step"] == "first":
        batch_states[user_id] = {"step": "last", "first_msg_id": msg_id}
        return await message.reply_text(
            "Silahkan Teruskan Pesan/File Terakhir dari Channel DataBase. (Forward with Qoute)\n\n"
            "atau Kirim Link Postingan dari Channel Database"
        )

    first_msg_id = state["first_msg_id"]
    last_msg_id = msg_id
    if last_msg_id < first_msg_id:
        batch_states.pop(user_id, None)
        return await message.reply_text("❌ Pesan terakhir tidak boleh lebih kecil dari pesan pertama.")

    data = f"get-{first_msg_id}-{last_msg_id}"
    code = encode_data(data)
    link = f"https://t.me/{BOT_USERNAME}?start={code}"
    await db.save_file(code, {"code": code, "title": f"Batch {first_msg_id}-{last_msg_id}", "type": "batch", "start": first_msg_id, "end": last_msg_id, "vip": False})
    batch_states.pop(user_id, None)
    await message.reply_text(
        f"Link Sharing File Berhasil Di Buat:\n\n{link}",
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔗 Bagikan Tautan", url=f"https://t.me/share/url?url={link}")]])
    )
