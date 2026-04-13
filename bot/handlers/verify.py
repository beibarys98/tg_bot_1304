from aiogram import Router, types
from bot.states import VerifyState
from bot.keyboards import main_menu_keyboard
from services.code_service import verify_code_for_telegram

router = Router()


@router.message(VerifyState.waiting_for_code)
async def verify_code_handler(message: types.Message, state):
    code = message.text.strip()
    ok, text = verify_code_for_telegram(code, message.from_user.id)
    await message.answer(text, reply_markup=main_menu_keyboard())
    await state.clear()