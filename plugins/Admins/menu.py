# =========================================================
# 📂 MENU
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton


ADMIN_HELP_TEXT = """
**❏ Perintah Untuk Admin Bot.**

├ /help - Untuk melihat keterangan command
├ /info - Untuk melihat masa aktif/status bot anda
├ /setdb - Untuk mengatur channel database anda
├ /addadmin - Untuk menambahkan admin bot
├ /deladmin - Untuk menghapus admin bot
├ /listadmin - Untuk menampilkan daftar admin
├ /users - Untuk cek pengguna bot
├ /broadcast - Untuk kirim pesan broadcast
├ /batch - Untuk membuat link lebih dari satu file
├ /genlink - Untuk buat tautan untuk satu posting
├ /protect - Untuk privasi konten anda
├ /addsub - Untuk menambahkan force sub ch/gc
├ /delsub - Untuk menghapus force sub ch/gc
├ /listsub - Untuk melihat daftar force sub
├ /addvip - Untuk menambahkan akses VVIP
├ /delvip - Untuk menghapus akses VVIP
├ /listvip - Untuk melihat daftar VVIP
└ /myvip - Untuk cek status VVIP
"""


def admin_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Help", callback_data="admin_help"), InlineKeyboardButton("Info", callback_data="admin_info")],
        [InlineKeyboardButton("Set DB", callback_data="admin_setdb"), InlineKeyboardButton("Users", callback_data="admin_users")],
        [InlineKeyboardButton("Add Admin", callback_data="admin_addadmin"), InlineKeyboardButton("Del Admin", callback_data="admin_deladmin")],
        [InlineKeyboardButton("List Admin", callback_data="admin_listadmin"), InlineKeyboardButton("Broadcast", callback_data="admin_broadcast")],
        [InlineKeyboardButton("Batch", callback_data="admin_batch"), InlineKeyboardButton("Genlink", callback_data="admin_genlink")],
        [InlineKeyboardButton("Protect", callback_data="admin_protect")],
        [InlineKeyboardButton("Add Sub", callback_data="admin_addsub"), InlineKeyboardButton("Del Sub", callback_data="admin_delsub")],
        [InlineKeyboardButton("List Sub", callback_data="admin_listsub")],
        [InlineKeyboardButton("VIP", callback_data="admin_vip")],
    ])


def back_button():
    return InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Kembali", callback_data="admin_back")]])
