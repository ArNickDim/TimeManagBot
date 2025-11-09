import asyncio

from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config.config import load_config, Config
import logging
from aiogram import Bot, Dispatcher
from handlers import user
from config.set_menu import set_main_menu

logger = logging.getLogger(__name__)

async def main():
    config: Config = load_config()
    logging.basicConfig(format=config.log.format, level=config.log.level)
    logger.info('Starting bot')

    bot = Bot(token=config.bot.token,
              default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    dp = Dispatcher()
    dp.include_router(user.router)

    await set_main_menu(bot=bot)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
