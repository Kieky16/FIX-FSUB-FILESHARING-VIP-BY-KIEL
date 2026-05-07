# =========================================================
# 📂 POST PARSER
# =========================================================
# Fungsi:
# ✔ bagian sistem bot
# ✔ modular structure
# ✔ clean pyrogram system
# =========================================================

async def parse_post(client, message):
    if message.forward_from_chat and message.forward_from_message_id:
        return message.forward_from_chat.id, message.forward_from_message_id

    if message.text:
        text = message.text.strip()
        if "t.me/c/" in text:
            try:
                parts = text.split("/")
                msg_id = int(parts[-1])
                chat_id = int("-100" + parts[-2])
                return chat_id, msg_id
            except Exception:
                return None, None

        if "t.me/" in text:
            try:
                parts = text.split("/")
                username = parts[-2]
                msg_id = int(parts[-1])
                chat = await client.get_chat(username)
                return chat.id, msg_id
            except Exception:
                return None, None

    return None, None
