import argparse
import sys
from pathlib import Path
from yt_dlp import YoutubeDL

def build_ydl_opts(output_dir: Path, embed_metadata: bool):
    postprocessors = [
        {
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "320",
        }
    ]
    if embed_metadata:
        postprocessors += [
            {"key": "EmbedThumbnail"},
            {"key": "FFmpegMetadata"},
        ]

    return {
        "format": "bestaudio/best",
        "outtmpl": str(output_dir / "%(uploader)s - %(title)s.%(ext)s"),
        "postprocessors": postprocessors,
        "writethumbnail": embed_metadata,
        "continuedl": True,
        "noprogress": False,
        "ignoreerrors": True,
        "paths": {"home": str(output_dir)},
        "quiet": False,
        "nocheckcertificate": True,
    }

def main():
    parser = argparse.ArgumentParser(description="YouTube → MP3 downloader (yt-dlp)")
    parser.add_argument("url", help="Ссылка на видео или плейлист")
    parser.add_argument("--output", "-o", default="downloads", help="Папка для сохранения")
    parser.add_argument("--no-metadata", action="store_true", help="Не встраивать обложку и теги")
    args = parser.parse_args()

    output_dir = Path(args.output).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    ydl_opts = build_ydl_opts(output_dir, embed_metadata=not args.no_metadata)

    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([args.url])
    except Exception as e:
        print(f"[Ошибка] {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
