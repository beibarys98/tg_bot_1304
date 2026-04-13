from aiogram import Router, types
from aiogram.filters import Command
from bot.states import SearchState
from services.code_service import is_registered, search_users

router = Router()


@router.message(Command("search"))
async def search_command_handler(message: types.Message, state):
    if not is_registered(message.from_user.id):
        await message.answer("❌ Сначала зарегистрируйтесь и подтвердите код.")
        return

    await state.set_state(SearchState.waiting_for_query)
    await message.answer("🔎 Введите ФИО, группу, предмет или вуз для поиска участника.")


@router.message(SearchState.waiting_for_query)
async def search_handler(message: types.Message, state):
    if not is_registered(message.from_user.id):
        await message.answer("❌ Сначала зарегистрируйтесь и подтвердите код.")
        return

    results = search_users(message.text.strip())

    if not results:
        await message.answer("🔍 Участники не найдены.")
        await state.clear()
        return

    lines = []
    for full_name, role, institution, group_name, subject_name, email in results:
        lines.append(
            f"👤 {full_name}\n"
            f"🎓 {role}\n"
            f"🏫 {institution}\n"
            f"👥 {group_name or '-'}\n"
            f"📘 {subject_name or '-'}\n"
            f"📧 {email or '-'}"
        )

    await message.answer("\n\n".join(lines))
    await state.clear()