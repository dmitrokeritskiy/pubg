import asyncio
import re
import time
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove, InlineKeyboardMarkup, \
    InlineKeyboardButton

# Замените на ваш токен бота (лучше использовать переменные окружения)
BOT_TOKEN = os.getenv("BOT_TOKEN", "8754394339:AAHL7pkjwYqX1eTQHn7gTQ9r5NDrBZgOU68")
# Замените на ID админов (лучше использовать переменные окружения)
ADMIN_ID_1 = int(os.getenv("ADMIN_ID_1", "5218516711"))
ADMIN_ID_2 = int(os.getenv("ADMIN_ID_2", "5561735675"))

bot = Bot(token=BOT_TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

# ... (весь остальной код вашего бота остается без изменений) ...

async def main():
    print("🤖 Бот-приложение PUBG MOBILE UC запущен!")
    print("🎯 Ожидание команд...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())