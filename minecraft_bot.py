"""
Telegram-бот для раздачи сборок Minecraft (через ссылки)
Библиотека: aiogram 3.x
Установка: pip install aiogram

Запуск: python minecraft_bot.py
"""

import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.types import (
    Message, CallbackQuery,
    InlineKeyboardMarkup, InlineKeyboardButton
)
from aiogram.filters import CommandStart, Command
from aiogram.fsm.storage.memory import MemoryStorage

# ─────────────────────────────────────────────
#  НАСТРОЙКИ — заполни перед запуском
# ─────────────────────────────────────────────
BOT_TOKEN = "8820414834:AAE4r9E5ao9u_KQi5LV4YrKqFakDj-_RxE4"

# Список сборок: { "название": ("описание", "ссылка на скачивание") }
BUILDS = {
    "⚔️ Vortex": (
        "Ванильная сборка для выживания. Версия 1.20.",
        "https://drive.google.com/file/d/1jCkpsMxVI00vRBIz6MCnkJHP6RtEimA5/view?usp=drive_link"
    ),
    "🏙️ FreshCraft": (
        "",
        "https://drive.google.com/file/d/1F350KhjoqWencOZldsJhiM41wHD0_BI0/view?usp=sharing"
    ),
    "🌿 Lost Souls": (
        "Магический модпак на Fabric. Зелья, посохи, ритуалы.",
        "https://drive.google.com/file/d/1x6SNvTmrgz6M0Rqe-Mp0MqGlM46VKHNf/view?usp=sharing"
    ),
    "🎮 Immortal 2.3": (
        "Магическая сборка.",
        "https://drive.google.com/file/d/1zL4daaPAR_4vWZGBkvW0xp2bM4zs8pGJ/view?usp=drive_link"
    ),
}
# ─────────────────────────────────────────────

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())


def builds_keyboard() -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(text=name, callback_data=f"build:{i}")]
        for i, name in enumerate(BUILDS)
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def build_by_index(index: int):
    items = list(BUILDS.items())
    if 0 <= index < len(items):
        return items[index]
    return None, None


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "👋 Привет! Я бот для скачивания сборок Minecraft.\n\n"
        "Выбери нужную сборку из списка ниже 👇",
        reply_markup=builds_keyboard()
    )


@dp.message(Command("list"))
async def cmd_list(message: Message):
    await message.answer(
        "📦 Доступные сборки:",
        reply_markup=builds_keyboard()
    )


@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "ℹ️ *Как пользоваться ботом:*\n\n"
        "1. Нажми /start или /list\n"
        "2. Выбери сборку из списка\n"
        "3. Получи ссылку на скачивание\n\n"
        "По вопросам: @твой\\_ник",
        parse_mode="Markdown"
    )


@dp.callback_query(F.data.startswith("build:"))
async def send_build(callback: CallbackQuery):
    index = int(callback.data.removeprefix("build:"))
    name, data = build_by_index(index)

    if name is None:
        await callback.answer("❌ Сборка не найдена", show_alert=True)
        return

    description, link = data
    await callback.answer()

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬇️ Скачать сборку", url=link)],
        [InlineKeyboardButton(text="◀️ Назад к списку", callback_data="back")]
    ])

    await callback.message.edit_text(
        f"📦 *{name}*\n\n"
        f"{description}\n\n"
        f"Нажми кнопку ниже чтобы скачать 👇",
        parse_mode="Markdown",
        reply_markup=keyboard
    )


@dp.callback_query(F.data == "back")
async def go_back(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        "📦 Доступные сборки:",
        reply_markup=builds_keyboard()
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
