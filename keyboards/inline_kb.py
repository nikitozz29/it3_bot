from aiogram.utils.keyboard import InlineKeyboardBuilder

def ikb_next_random():
    keyboard = InlineKeyboardBuilder()
    keyboard.button(
        text='Хочу ещё факт',
        callback_data='more_random'
    )
    keyboard.button(
        text='Хватит!',
        callback_data='stop_random'
    )
    return keyboard.as_markup()