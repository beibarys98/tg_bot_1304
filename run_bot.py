import asyncio
from database.db import init_db
from bot.bot import bot, dp


async def main():
    init_db()
    print("🚀 Bot started...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())