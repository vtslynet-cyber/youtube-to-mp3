# YouTube MP3 Downloader (yt-dlp)

Простой кросс-платформенный скрипт для скачивания аудио из YouTube (и многих других сайтов, которые поддерживает yt-dlp) в формате **MP3** с извлечением метаданных и обложки (если доступно).

## Возможности
- Скачивание **одного видео** или **целого плейлиста**
- Конвертация звука в **MP3 320 kbps** (требуется `ffmpeg`)
- Вставка обложки (thumbnail) и тегов (artist, title) в MP3
- Понятные имена файлов: `%(uploader)s - %(title)s.%(ext)s`
- Продолжение докачки, если прервалось

## Установка
### 1)Можно запускать готовыми скриптами:
- **Windows:** `run.bat "URL"`
-Вставьте ссылку на видео 
- **Linux/macOS:** `bash run.sh "URL"`
-Вставьте ссылку на видео 

### 2) Python + зависимости
```bash
python -m venv venv
# Windows:
venv\Scripts\pip install -r requirements.txt
# Linux/macOS:
venv/bin/pip install -r requirements.txt
```

### 3) FFmpeg (обязательно для конвертации в MP3)
- Windows: скачай сборку с https://www.gyan.dev/ffmpeg/builds/ , добавь `ffmpeg.exe` в `PATH`
- macOS: `brew install ffmpeg`
- Linux: `sudo apt-get install ffmpeg` (или пакетный менеджер твоей системы)

## Использование

```bash
# Скачивание одного видео как MP3
python downloader.py "https://www.youtube.com/watch?v=XXXXXXXX"

# Скачивание плейлиста целиком как MP3
python downloader.py "https://www.youtube.com/playlist?list=XXXXXXXX"

# Папка для сохранения (по умолчанию ./downloads)
python downloader.py "URL" --output "D:/Music"

# Пропустить встраивание обложки и тегов
python downloader.py "URL" --no-metadata
```

## Важно (правообладатели и ToS)
Используй скрипт только для контента, на который у тебя есть права. На некоторых платформах загрузка может противоречить их Условиям использования.
