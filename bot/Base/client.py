# =========================================================
# 📂 CLIENT
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

from pyrogram import Client
from config import API_ID, API_HASH, BOT_TOKEN

app = Client(
    name="ForceSubBot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    plugins=dict(root="plugins_fix")
)
