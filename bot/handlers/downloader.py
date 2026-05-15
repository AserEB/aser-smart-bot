from aiogram import Router
from aiogram.types import Message, CallbackQuery, FSInputFile

from bot.keyboards.inline import quality_keyboard
from bot.downloader.youtube import download_video

router = Router()

# ─────────────────────────────
# 1. HANDLE YOUTUBE LINK
# ─────────────────────────────


@router.message()
async def handle_links(message: Message):
    text = message.text

    if not text:
        return

    if "youtube.com" in text or "youtu.be" in text:
        await message.answer("🎬 Choose quality:")
        await message.answer(
            "👇 Select format below:",
            reply_markup=quality_keyboard(text)
        )

# ─────────────────────────────
# 2. HANDLE BUTTON CLICK
# ─────────────────────────────


@router.callback_query()
async def handle_quality(call: CallbackQuery):
    try:
        quality, url = call.data.split("|")

        await call.message.answer("⏳ Downloading... please wait")

        file_path = download_video(url, quality)

        file = FSInputFile(file_path)

        # MP3 send
        if quality == "mp3":
            await call.message.answer_audio(
                audio=file,
                caption="🎵 Downloaded by AserSmartBot"
            )
        else:
            await call.message.answer_video(
                video=file,
                caption="🎬 Downloaded by AserSmartBot"
            )

        await call.answer()

    except Exception as e:
        await call.message.answer(f"❌ Error: {str(e)}")
