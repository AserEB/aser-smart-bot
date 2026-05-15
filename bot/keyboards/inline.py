from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def quality_keyboard(url: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🎵 MP3", callback_data=f"mp3|{url}")
        ],
        [
            InlineKeyboardButton(text="📱 360p", callback_data=f"360|{url}")
        ],
        [
            InlineKeyboardButton(text="⭐ 720p", callback_data=f"720|{url}")
        ]
    ])
