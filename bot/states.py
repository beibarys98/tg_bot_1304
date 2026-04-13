from aiogram.fsm.state import State, StatesGroup


class VerifyState(StatesGroup):
    waiting_for_code = State()


class AIState(StatesGroup):
    chatting = State()


class SearchState(StatesGroup):
    waiting_for_query = State()