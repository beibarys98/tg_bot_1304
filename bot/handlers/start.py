from aiogram import Router, types
from aiogram.filters import CommandStart
from bot.keyboards import main_menu_keyboard
from core.config import SITE_URL

router = Router()


@router.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer(
        "👋 Добро пожаловать в образовательную платформу.\n\n"
        "1. Сначала зарегистрируйтесь на сайте.\n"
        f"2. Сайт: {SITE_URL}\n"
        "3. Получите цифровой код.\n"
        "4. Вернитесь в бот и подтвердите код.\n\n"
        "После этого вам будут доступны учебные функции.",
        reply_markup=main_menu_keyboard(),
    )