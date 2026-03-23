from aiogram import Router, F
from aiogram.types import Message

router = Router()

@router.message(F.text.contains('привет'))
async def hello(message: Message):
    await message.answer('И тебе привет!')

@router.message(F.text.contains('пока'))
async def hello(message: Message):
    await message.answer('До встречи!')

@router.message(F.photo)
async def photo_handler(message: Message):
    await message.answer('Спасибо за фотографию!')

@router.message()
async def any_message(message: Message):
    await message.answer('Я пока не знаю, что ответить.')