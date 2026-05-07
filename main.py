# =========================================================
# 📂 MAIN
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

"""
========================================================
 FSUB FILE SHARING VVIP BOT
 Main Startup File
========================================================
 Fungsi:
 - Menjalankan bot
 - Load seluruh plugin
 - Start Pyrogram client
========================================================
"""

from bot.Base.client import app

if __name__ == "__main__":
    print("Bot berhasil dijalankan...")
    app.run()
