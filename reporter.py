# reporter.py
from telegram import Bot
import asyncio

async def send_report_async(domain, score, original):
    bot = Bot(token="YOUR_TOKEN")
    text = f"""
🚨 **FIŞİNQ AŞKARLANDI**

**Fake:** `{domain}`
**Əsl:** `{original}`
**Ehtimal:** `{score:.2%}`
**Vaxt:** `{time.strftime('%Y-%m-%d %H:%M')}`
**Status:** Bloklandı
    """
    await bot.send_message(chat_id="YOUR_CHAT_ID", text=text, parse_mode='Markdown')

def send_report(domain, score, original):
    asyncio.run(send_report_async(domain, score, original))