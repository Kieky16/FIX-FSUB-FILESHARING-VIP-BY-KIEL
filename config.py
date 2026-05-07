# =========================================================
# 📂 CONFIG
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

"""
========================================================
 CONFIG FILE
========================================================
 Isi semua kebutuhan bot:
 - API Telegram
 - MongoDB
 - Owner
 - Payment / VIP
========================================================
"""

import os

# ================= BASIC =================
API_ID = int(os.getenv("API_ID", "123456"))
API_HASH = os.getenv("API_HASH", "your_api_hash")
BOT_TOKEN = os.getenv("BOT_TOKEN", "your_bot_token")

# ================= DATABASE =================
MONGO_URI = os.getenv("MONGO_URI", "your_mongo_uri")
DB_NAME = os.getenv("DB_NAME", "fsub_filesharing_bot")

# ================= OWNER =================
OWNER_ID = int(os.getenv("OWNER_ID", "123456789"))

# ================= BOT =================
BOT_USERNAME = os.getenv("BOT_USERNAME", "YourBotUsername").replace("@", "")
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "").replace("@", "")
PROTECT_CONTENT = os.getenv("PROTECT_CONTENT", "False").lower() in ["1", "true", "yes", "on"]

# ================= PAYMENT / VIP =================
QRIS_IMAGE = os.getenv("QRIS_IMAGE", "")  # isi file_id / url QRIS jika ada
PAYMENT_TEXT = os.getenv(
    "PAYMENT_TEXT",
    "Silakan lakukan pembayaran VVIP, lalu kirim bukti pembayaran ke admin."
)

# ================= TEXT =================
FORCE_SUB_TEXT = (
    "**Hallo**, {name}\n\n"
    "anda harus bergabung ke channel/group terlebih dahulu "
    "untuk melihat file yang saya bagikan.\n\n"
    "Silakan klik button di bawah ini :"
)
