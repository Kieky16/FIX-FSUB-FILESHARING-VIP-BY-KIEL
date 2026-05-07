# =========================================================
# 📂 FORCESUB
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

from pyrogram import Client, filters
from bot.db_funcs.core import db
from bot.decorators.admin import admin_filter


@Client.on_message(filters.command("addsub") & admin_filter)
async def addsub_cmd(client, message):
    if len(message.command) < 2:
        return await message.reply_text("Gunakan:\n`/addsub -100xxxxxxxxxx`")
    try:
        chat_id = int(message.command[1])
    except ValueError:
        return await message.reply_text("❌ ID tidak valid.")
    if not str(chat_id).startswith("-100"):
        return await message.reply_text("❌ ID harus format `-100xxxxxxxxxx`.")
    if await db.force_sub_exists(chat_id):
        return await message.reply_text("⚠️ Force sub sudah ada.")

    title = f"Force Sub {chat_id}"
    link = None
    try:
        chat = await client.get_chat(chat_id)
        title = chat.title or title
        if chat.username:
            link = f"https://t.me/{chat.username}"
        elif chat.invite_link:
            link = chat.invite_link
        else:
            invite = await client.create_chat_invite_link(chat_id)
            link = invite.invite_link
    except Exception:
        pass

    await db.add_force_sub(chat_id=chat_id, title=title, link=link)
    await message.reply_text(
        f"✅ Force sub berhasil ditambahkan.\n\n"
        f"📌 Nama: **{title}**\n"
        f"🆔 ID: `{chat_id}`\n"
        f"🔗 Link: {link if link else 'Tidak tersedia'}"
    )


@Client.on_message(filters.command("delsub") & admin_filter)
async def delsub_cmd(client, message):
    if len(message.command) < 2:
        return await message.reply_text("Gunakan:\n`/delsub -100xxxxxxxxxx`")
    try:
        chat_id = int(message.command[1])
    except ValueError:
        return await message.reply_text("❌ ID tidak valid.")
    deleted = await db.del_force_sub(chat_id)
    if deleted:
        await message.reply_text(f"✅ Force sub berhasil dihapus:\n`{chat_id}`")
    else:
        await message.reply_text("❌ ID tidak ada di daftar force sub.")


@Client.on_message(filters.command("listsub") & admin_filter)
async def listsub_cmd(client, message):
    subs = await db.get_force_subs()
    if not subs:
        return await message.reply_text("❌ Belum ada force sub.")
    text = "**📋 Daftar Force Sub:**\n\n"
    for i, sub in enumerate(subs, 1):
        text += f"{i}. **{sub.get('title', 'Channel')}**\nID: `{sub.get('chat_id')}`\nLink: {sub.get('link') or 'Tidak tersedia'}\n\n"
    await message.reply_text(text)
