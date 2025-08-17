#!/usr/bin/env bash
# Запуск: bash run.sh "URL"
if [ -z "$1" ]; then
  echo 'Укажите URL. Пример: bash run.sh "https://www.youtube.com/watch?v=XXXXXXXX"'
  exit 1
fi
python3 downloader.py "$1"
