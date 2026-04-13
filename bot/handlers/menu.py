from aiogram import Router, types, F

from bot.states import VerifyState, AIState, SearchState

router = Router()


@router.callback_query(F.data == "verify_code")
async def verify_code_menu(callback: types.CallbackQuery, state):
    await state.set_state(VerifyState.waiting_for_code)
    await callback.message.answer("🔐 Введите 8-значный код с сайта.")
    await callback.answer()


@router.callback_query(F.data == "profile")
async def profile_menu(callback: types.CallbackQuery):
    await callback.message.answer(
        "👤 Чтобы открыть профиль, используйте команду /profile после подтверждения кода."
    )
    await callback.answer()


@router.callback_query(F.data == "ai_chat")
async def ai_chat_menu(callback: types.CallbackQuery, state):
    await state.set_state(AIState.chatting)
    await callback.message.answer("🧠 Режим AI включён. Напишите ваш вопрос.")
    await callback.answer()


@router.callback_query(F.data == "search")
async def search_menu(callback: types.CallbackQuery, state):
    await state.set_state(SearchState.waiting_for_query)
    await callback.message.answer("🔎 Введите ФИО, группу, предмет или вуз.")
    await callback.answer()


@router.callback_query(F.data == "features")
async def features_menu(callback: types.CallbackQuery):
    await callback.message.answer(
        "📚 Возможности:\n"
        "• AI-помощник\n"
        "• объяснение тем\n"
        "• помощь с конспектами\n"
        "• помощь с письмами преподавателю\n"
        "• поиск студентов и преподавателей\n"
        "• основа под расписание, дедлайны и материалы"
    )
    await callback.answer()


@router.callback_query(F.data == "vip_service")
async def vip_service_menu(callback: types.CallbackQuery):
    await callback.message.answer(
        "💎 VIP сервис\n\n"
        "Покупка временно закрыта, так как бот пока находится в демо-версии.\n"
        "Пожалуйста, дождитесь следующего обновления."
    )
    await callback.answer()