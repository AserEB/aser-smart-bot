import yt_dlp
import os
import time

DOWNLOAD_FOLDER = "downloads/youtube"
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)


def download_video(url: str, quality: str = "360"):

    # 🔥 STABLE OPTIONS (ANTI TIMEOUT + ANTI BLOCK)
    ydl_opts = {
        "outtmpl": f"{DOWNLOAD_FOLDER}/%(title)s.%(ext)s",
        "noplaylist": True,
        "quiet": True,

        # ⚡ NETWORK FIXES
        "socket_timeout": 120,
        "retries": 15,
        "fragment_retries": 15,

        # ⚡ SLOW NETWORK FIX
        "concurrent_fragment_downloads": 1,

        # ⚡ AVOID BLOCKS
        "http_headers": {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        },

        # ⚡ SLOW DOWN REQUESTS (VERY IMPORTANT)
        "sleep_interval": 2,
        "max_sleep_interval": 5,
    }

    # 🎯 QUALITY CONTROL
    if quality == "mp3":
        ydl_opts["format"] = "bestaudio/best"
        ydl_opts["postprocessors"] = [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }]

    elif quality == "360":
        ydl_opts["format"] = "best[height<=360]"

    elif quality == "720":
        ydl_opts["format"] = "best[height<=720]"

    else:
        ydl_opts["format"] = "best"

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)

            # wait a bit (stability fix)
            time.sleep(1)

            file_path = ydl.prepare_filename(info)

            # MP3 fix
            if quality == "mp3":
                file_path = file_path.rsplit(".", 1)[0] + ".mp3"

            return file_path

    except Exception as e:
        raise Exception(f"Download failed (network blocked or timeout): {e}")
