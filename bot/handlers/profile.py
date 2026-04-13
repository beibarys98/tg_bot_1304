from aiogram import Router, types
from aiogram.filters import Command
from services.code_service import get_profile_by_telegram_id, is_registered

router = Router()


@router.message(Command("profile"))
async def profile_handler(message: types.Message):
    if not is_registered(message.from_user.id):
        await message.answer("❌ Сначала пройдите регистрацию на сайте и подтвердите код в боте.")
        return

    profile = get_profile_by_telegram_id(message.from_user.id)
    if not profile:
        await message.answer("⚠️ Профиль не найден.")
        return

    full_name, role, institution, group_name, subject_name, email = profile

    text = (
        f"👤 ФИО: {full_name}\n"
        f"🎓 Роль: {role}\n"
        f"🏫 Учебное заведение: {institution}\n"
        f"👥 Группа: {group_name or '-'}\n"
        f"📘 Предмет: {subject_name or '-'}\n"
        f"📧 Email: {email or '-'}"
    )
    await message.answer(text)