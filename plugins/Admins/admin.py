# =========================================================
# 📂 ADMIN
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

from pyrogram import Client, filters
from bot.db_funcs.core import db
from bot.decorators.admin import admin_filter, owner_filter
from plugins.Admins.menu import admin_menu, ADMIN_HELP_TEXT, back_button
from config import OWNER_ID


@Client.on_callback_query(filters.regex("^admin_"))
async def admin_callback(client, callback_query):
    user_id = callback_query.from_user.id
    if not await db.is_admin(user_id):
        return await callback_query.answer("Khusus admin.", show_alert=True)

    data = callback_query.data
    msg = callback_query.message

    if data == "admin_back":
        return await msg.edit_text("👑 **Menu Admin Bot**\n\nSilakan pilih command di bawah ini:", reply_markup=admin_menu())

    if data == "admin_help":
        return await msg.edit_text(ADMIN_HELP_TEXT, reply_markup=back_button())

    if data == "admin_info":
        db_channel = await db.get_db_channel()
        subs = await db.get_force_subs()
        users = await db.total_users()
        admins = await db.get_admins()
        protect = await db.get_protect()
        vips = await db.get_all_vips()
        text = f"""
**ℹ️ Info Bot**

Status Bot: Aktif
Database Channel: `{db_channel if db_channel else "Belum diset"}`
Force Sub: `{len(subs)}`
Total User: `{users}`
Total Admin: `{len(admins)}`
Total VIP: `{len(vips)}`
Protect: `{"ON" if protect else "OFF"}`
"""
        return await msg.edit_text(text, reply_markup=back_button())

    if data == "admin_users":
        total = await db.total_users()
        return await msg.edit_text(f"👥 Total pengguna bot: `{total}`", reply_markup=back_button())

    if data == "admin_listadmin":
        admins = await db.get_admins()
        text = "**👑 Daftar Admin:**\n\n"
        for i, admin_id in enumerate(admins, 1):
            role = "Owner" if admin_id == OWNER_ID else "Admin"
            text += f"{i}. `{admin_id}` - {role}\n"
        return await msg.edit_text(text, reply_markup=back_button())

    if data == "admin_listsub":
        subs = await db.get_force_subs()
        if not subs:
            text = "❌ Belum ada force sub."
        else:
            text = "**📋 Daftar Force Sub:**\n\n"
            for i, sub in enumerate(subs, 1):
                text += f"{i}. **{sub.get('title', 'Channel')}**\nID: `{sub.get('chat_id')}`\nLink: {sub.get('link') or 'Tidak tersedia'}\n\n"
        return await msg.edit_text(text, reply_markup=back_button())

    if data == "admin_batch":
        from plugins.Admins.batch import batch_states
        if not await db.get_db_channel():
            return await msg.edit_text("❌ Channel database belum diset.\n\nGunakan:\n`/setdb -100xxxxxxxxxx`", reply_markup=back_button())
        batch_states[user_id] = {"step": "first"}
        return await msg.edit_text("Silahkan Teruskan Pesan/File Pertama dari Channel Database. (Forward with Quote)\n\natau Kirim Link Postingan dari Channel Database")

    if data == "admin_genlink":
        from plugins.Admins.genlink import genlink_states
        if not await db.get_db_channel():
            return await msg.edit_text("❌ Channel database belum diset.\n\nGunakan:\n`/setdb -100xxxxxxxxxx`", reply_markup=back_button())
        genlink_states[user_id] = True
        return await msg.edit_text("Silahkan Teruskan Pesan/File dari Channel Database.\n\natau Kirim Link Postingan dari Channel Database")

    texts = {
        "admin_setdb": "Gunakan format:\n`/setdb -100xxxxxxxxxx`",
        "admin_addadmin": "Gunakan format:\n`/addadmin user_id`",
        "admin_deladmin": "Gunakan format:\n`/deladmin user_id`",
        "admin_broadcast": "Reply pesan lalu ketik:\n`/broadcast`",
        "admin_protect": "Gunakan:\n`/protect on`\natau\n`/protect off`",
        "admin_addsub": "Gunakan format:\n`/addsub -100xxxxxxxxxx`",
        "admin_delsub": "Gunakan format:\n`/delsub -100xxxxxxxxxx`",
        "admin_vip": "Gunakan:\n`/addvip user_id hari`\n`/delvip user_id`\n`/listvip`",
    }
    await msg.edit_text(texts.get(data, "Command tidak dikenal."), reply_markup=back_button())


@Client.on_message(filters.command("help") & admin_filter)
async def help_cmd(client, message):
    await message.reply_text(ADMIN_HELP_TEXT)


@Client.on_message(filters.command("info") & admin_filter)
async def info_cmd(client, message):
    db_channel = await db.get_db_channel()
    subs = await db.get_force_subs()
    users = await db.total_users()
    admins = await db.get_admins()
    protect = await db.get_protect()
    vips = await db.get_all_vips()
    text = f"""
**ℹ️ Info Bot**

Status Bot: Aktif
Database Channel: `{db_channel if db_channel else "Belum diset"}`
Force Sub: `{len(subs)}`
Total User: `{users}`
Total Admin: `{len(admins)}`
Total VIP: `{len(vips)}`
Protect: `{"ON" if protect else "OFF"}`
"""
    await message.reply_text(text)


@Client.on_message(filters.command("addadmin") & owner_filter)
async def addadmin_cmd(client, message):
    if len(message.command) < 2:
        return await message.reply_text("Gunakan format:\n`/addadmin user_id`")
    try:
        user_id = int(message.command[1])
    except ValueError:
        return await message.reply_text("❌ User ID tidak valid.")
    if user_id == OWNER_ID:
        return await message.reply_text("Owner sudah otomatis menjadi admin.")
    await db.add_admin(user_id)
    await message.reply_text(f"✅ Admin berhasil ditambahkan:\n`{user_id}`")


@Client.on_message(filters.command("deladmin") & owner_filter)
async def deladmin_cmd(client, message):
    if len(message.command) < 2:
        return await message.reply_text("Gunakan format:\n`/deladmin user_id`")
    try:
        user_id = int(message.command[1])
    except ValueError:
        return await message.reply_text("❌ User ID tidak valid.")
    if user_id == OWNER_ID:
        return await message.reply_text("❌ Owner tidak bisa dihapus.")
    await db.del_admin(user_id)
    await message.reply_text(f"✅ Admin berhasil dihapus:\n`{user_id}`")


@Client.on_message(filters.command("listadmin") & admin_filter)
async def listadmin_cmd(client, message):
    admins = await db.get_admins()
    text = "**👑 Daftar Admin:**\n\n"
    for i, admin_id in enumerate(admins, 1):
        role = "Owner" if admin_id == OWNER_ID else "Admin"
        text += f"{i}. `{admin_id}` - {role}\n"
    await message.reply_text(text)


@Client.on_message(filters.command("users") & admin_filter)
async def users_cmd(client, message):
    total = await db.total_users()
    await message.reply_text(f"👥 Total pengguna bot: `{total}`")
