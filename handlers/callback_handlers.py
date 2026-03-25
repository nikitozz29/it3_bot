from aiogram import Router, Bot, F
from aiogram.types import CallbackQuery, InputMediaPhoto
from aiogram.enums import ChatAction


from resources import resource
from cls.deep_seek import DeepSeek, DeepSeekMessage
from keyboards.inline_kb import ikb_next_random

callback_router = Router()

@callback_router.callback_query(F.data == 'more_random')
async def one_more_random(callback: CallbackQuery, bot: Bot):
    await bot.send_chat_action(
        chat_id=callback.from_user.id,
        action=ChatAction.TYPING,
    )

    deep_seek_client = DeepSeek()
    message_list = DeepSeekMessage(resource.prompts['random'])
    response = await deep_seek_client.request(message_list)
    await bot.edit_message_media(
        chat_id=callback.from_user.id,
        message_id=callback.message.message_id,
        media=InputMediaPhoto(
            media=resource.images['random'],
            caption=response,
        ),
        reply_markup=ikb_next_random(),
    )