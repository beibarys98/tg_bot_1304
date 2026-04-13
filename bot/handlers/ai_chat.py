from aiogram import Router, types
from bot.states import AIState
from services.code_service import is_registered
from services.user_service import can_use_ai, increment_ai_usage
from services.ai_service import get_ai_response

router = Router()


@router.message(AIState.chatting)
async def ai_chat_handler(message: types.Message, state):
    user_id = message.from_user.id

    if not is_registered(user_id):
        await message.answer("❌ Сначала зарегистрируйтесь через сайт и подтвердите код.")
        return

    allowed, used, remaining = can_use_ai(user_id)
    if not allowed:
        await message.answer("❌ Лимит бесплатных запросов исчерпан.")
        return

    increment_ai_usage(user_id)
    wait_msg = await message.answer("⏳ Думаю...")
    answer = get_ai_response(user_id, message.text)

    footer = "\n\n♾ PRO" if remaining == -1 else f"\n\n📌 Осталось бесплатных запросов: {max(remaining - 1, 0)}"
    await wait_msg.edit_text(answer + footer)