from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from lexicon.lexicon import LEXICON_BUTTONS_RU, LEXICON_RU
from keyboards.keyboards import choose_timezone_keyboard
from service.service import check_timezone

router = Router()
keyboard = choose_timezone_keyboard
# обработка команды старт, выбор часового пояса
@router.message(CommandStart())
async def process_start_command(message:Message):
    await message.answer(text=LEXICON_RU['/start'],reply_markup=choose_timezone_keyboard)

# обработка команды по смене часового пояса, клавиатура смены пояса
@router.message(Command('change_timezone'))
async def process_change_time_zone(message:Message):
    await message.answer(text=LEXICON_BUTTONS_RU['choose_timezone'], reply_markup=choose_timezone_keyboard)

# установка часового пояса, выбранного пользователем c помощью инлайн кнопок
@router.callback_query(F.data.startswith('UTC'))
async def set_timezone(callback:CallbackQuery):
    await callback.bot.send_message(callback.from_user.id, text=check_timezone(callback.data))
    await callback.answer(text=check_timezone(callback.data))

@router.message(F.text.lower().startswith('utc'))
async def process_handchange_time_zone(message:Message):
    await message.answer(text=check_timezone(message.text))