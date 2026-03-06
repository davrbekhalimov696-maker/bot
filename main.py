import asyncio
import logging
import os # Yangi qo'shildi
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton

# Tokenni bevosita yozish o'rniga, serverning Environment Variables qismiga qo'yish xavfsizroq
TOKEN = os.getenv("8474426912:AAF9dB-WOwd5b3GbMRnzJkVT5VtVHQQAFEw")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    url = "https://evaelfiehub.com/"
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Porno World: Start", web_app=WebAppInfo(url=url))]
    ])
    await message.answer(
        f"Salom {message.from_user.first_name}!\n"
        f"Porno Worldga xush kelibsiz. Boshlash uchun tugmani bosing:",
        reply_markup=kb
    )

async def main():
    logging.basicConfig(level=logging.INFO)
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot to'xtatildi")