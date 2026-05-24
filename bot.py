import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiohttp import web

# Твой токен
TOKEN = "8896095673:AAHzTaomGtU61xNTrWnOkzplVNkCBgtNPI0"
ADMIN_USER = "@Progrelgoy"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# --- Веб-сервер для Render (чтобы не спал) ---
async def web_handler(request):
    return web.Response(text="Bot is running!")

async def start_web():
    app = web.Application()
    app.router.add_get('/', web_handler)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 10000))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()

# --- Логика бота ---
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    text = (
        "Привет! Я бот для приёма заявок на разработку.\n"
        "Стек: Python, Java, Dart.\n\n"
        "Скопируй и заполни анкету:\n\n"
        "📌 Тема:\n"
        "🛠 Язык:\n"
        "📝 Описание:\n"
        "⏳ Сроки:\n"
        "💰 Бюджет:"
    )
    await message.answer(text)

@dp.message()
async def echo_handler(message: types.Message):
    # Если в сообщении есть слово "Тема" (из анкеты), пересылаем
    if "📌" in message.text or "Тема" in message.text:
        try:
            forward_text = f"📩 Новая заявка от @{message.from_user.username or 'user'}:\n\n{message.text}"
            await bot.send_message(chat_id=ADMIN_USER, text=forward_text)
            await message.answer("✅ Заявка отправлена разработчику!")
        except Exception:
            await message.answer("Ошибка отправки. Пиши напрямую @Progrelgoy")
    else:
        await message.answer("Я принимаю только заполненные анкеты. Напиши /start для получения шаблона.")

# --- Запуск ---
async def main():
    await start_web()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())