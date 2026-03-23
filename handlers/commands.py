from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command

from it3_bot.cls import Reader, enums
from it3_bot.cls.enums import ResourcePath, ResourceFileName
from it3_bot.keyboards.reply_kb import kb_main_menu
from it3_bot.cls.deep_seek import DeepSeek, DeepSeekMessage

command_router = Router()

@command_router.message(Command('start'))
async def com_start_handler(message: Message):
    reader = Reader(
        enums.ResourcePath.RESOURCE_DIR.value /
        enums.ResourcePath.MESSAGES_DIR.value /
        enums.ResourceFileName.MAIN_MESSAGE.value
    )
    message_text = await reader.load()

    await message.answer(
        text=message_text,
        reply_markup=kb_main_menu(),
    )