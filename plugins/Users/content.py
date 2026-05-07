# =========================================================
# 📂 CONTENT
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

from pyrogram import Client, filters
from bot.db_funcs.core import db
from bot.helpers.forcesub import check_user_force_sub, get_force_sub_buttons
from bot.utils.codec import decode_data


async def send_file_by_code(client, message, code):
    try:
        decoded = decode_data(code)
    except Exception:
        return await message.reply_text("❌ Link tidak valid.")

    if not decoded.startswith("get-"):
        return await message.reply_text("❌ Link tidak valid.")

    try:
        _, start, end = decoded.split("-")
        start = int(start)
        end = int(end)
    except Exception:
        return await message.reply_text("❌ Format link rusak.")

    file_data = await db.get_file(code)
    if file_data and file_data.get("vip") and not await db.is_vip(message.chat.id):
        return await message.reply_text("🔒 Konten ini khusus VVIP.\n\nGunakan /vip untuk melihat info akses VVIP.")

    db_channel = await db.get_db_channel()
    protect = await db.get_protect()
    if not db_channel:
        return await message.reply_text("❌ Database channel belum diset.")

    sent = 0
    for msg_id in range(start, end + 1):
        try:
            await client.copy_message(chat_id=message.chat.id, from_chat_id=db_channel, message_id=msg_id, protect_content=protect)
            sent += 1
        except Exception as e:
            print(f"COPY ERROR | msg_id={msg_id} | error={e}")
            continue

    if sent == 0:
        await message.reply_text("❌ File gagal dikirim. Pastikan bot admin di channel database dan message ID benar.")


async def show_user_file_list(client, message):
    files = await db.get_all_files()
    if not files:
        return await message.reply_text("Belum ada file yang tersedia.")
    text = "📂 **Daftar Konten Tersedia:**\n\n"
    for i, file in enumerate(files, 1):
        title = file.get("title", "File")
        code = file.get("code")
        tag = " 🔒 VVIP" if file.get("vip") else ""
        if code:
            text += f"{i}. /get {code} - {title}{tag}\n"
    text += "\nGunakan perintah di atas untuk mengambil file."
    await message.reply_text(text)


@Client.on_message(filters.private & filters.command("get"))
async def get_cmd(client, message):
    user = message.from_user
    not_joined = await check_user_force_sub(client, user.id)
    if not_joined:
        buttons = await get_force_sub_buttons(client, not_joined)
        name = user.first_name or user.username or "Pengguna"
        return await message.reply_text(
            f"**Hallo {name}**\n\nAnda harus bergabung channel / group terlebih dahulu untuk melihat file yang saya bagikan.\n\nSilahkan klik semua button / tombol di bawah ini :",
            reply_markup=buttons
        )
    if len(message.command) < 2:
        return await message.reply_text("❌ Format salah.\n\nGunakan:\n`/get kodefile`")
    await send_file_by_code(client, message, message.command[1])


@Client.on_callback_query(filters.regex("^open_get_menu$"))
async def open_get_menu(client, callback_query):
    user = callback_query.from_user
    not_joined = await check_user_force_sub(client, user.id)
    if not_joined:
        return await callback_query.answer("Kamu harus join semua channel/group terlebih dahulu.", show_alert=True)
    await callback_query.message.delete()
    await show_user_file_list(client, callback_query.message)


@Client.on_callback_query(filters.regex("^getfile_"))
async def getfile_callback(client, callback_query):
    user = callback_query.from_user
    not_joined = await check_user_force_sub(client, user.id)
    if not_joined:
        return await callback_query.answer("Kamu harus join semua channel/group terlebih dahulu.", show_alert=True)
    code = callback_query.data.replace("getfile_", "")
    await callback_query.answer("Mengirim file...")
    await send_file_by_code(client, callback_query.message, code)
