import os
from pyrogram import Client, filters
from pyrogram.types import ChatAction
import openai
import asyncio

openai.api_key = os.getenv("OPENAI_API_KEY")

app = Client("session", api_id=int(os.getenv("API_ID")), api_hash=os.getenv("API_HASH"))

system_prompt = """Ты — я. Отвечай коротко, по делу, неформально, как я: "Окей давай", "погнали", "готово". Русский, без воды, без "как ИИ"."""

@app.on_message(filters.private & ~filters.me)
async def reply(client, msg):
    await client.send_chat_action(msg.chat.id, ChatAction.TYPING)
    await asyncio.sleep(1.2)
    try:
        resp = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": msg.text}],
            temperature=0.85,
            max_tokens=150
        ).choices[0].message.content
        await msg.reply(resp)
    except: pass

app.run()
