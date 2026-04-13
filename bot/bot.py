from aiogram import Bot, Dispatcher
from core.config import BOT_TOKEN
from bot.handlers.start import router as start_router
from bot.handlers.verify import router as verify_router
from bot.handlers.profile import router as profile_router
from bot.handlers.ai_chat import router as ai_router
from bot.handlers.search import router as search_router
from bot.handlers.menu import router as menu_router

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

dp.include_router(start_router)
dp.include_router(menu_router)
dp.include_router(verify_router)
dp.include_router(profile_router)
dp.include_router(ai_router)
dp.include_router(search_router)