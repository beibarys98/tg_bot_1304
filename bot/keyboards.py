from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ Подтвердить код", callback_data="verify_code")],
            [InlineKeyboardButton(text="👤 Профиль", callback_data="profile")],
            [InlineKeyboardButton(text="🧠 AI-помощник", callback_data="ai_chat")],
            [InlineKeyboardButton(text="🔎 Поиск участников", callback_data="search")],
            [InlineKeyboardButton(text="📚 Возможности", callback_data="features")],
            [InlineKeyboardButton(text="💎 VIP сервис", callback_data="vip_service")],
        ]
    )