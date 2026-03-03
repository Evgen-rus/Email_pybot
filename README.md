# Email Pybot

Простой скрипт для отправки писем через Яндекс SMTP.

## Установка

```bash
pip install -r requirements.txt
```

## Настройка

1. Скопируй `.env.example` в `.env`:
   ```bash
   cp .env.example .env
   ```

2. Заполни переменные в `.env`:
   - `YANDEX_EMAIL` — email Яндекса
   - `YANDEX_APP_PASSWORD` — пароль приложения (не основной пароль)
   - `TO_EMAIL` — адрес получателя

Пароль приложения создаётся в [настройках Яндекс ID](https://id.yandex.ru/) → Безопасность → Пароли приложений и должен быть включён доступ по IMAP/SMTP в настройках почты.

## Запуск

```bash
python send_test_email.py
```
