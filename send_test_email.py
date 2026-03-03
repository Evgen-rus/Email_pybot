import os
import smtplib
from email.message import EmailMessage

from dotenv import load_dotenv


def get_required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise ValueError(f"Не задана переменная окружения: {name}")
    return value


def send_test_email() -> None:
    load_dotenv()

    smtp_server = "smtp.yandex.com"
    smtp_port = 465

    sender_email = get_required_env("YANDEX_EMAIL")
    app_password = get_required_env("YANDEX_APP_PASSWORD")
    to_email = get_required_env("TO_EMAIL")

    message = EmailMessage()
    message["From"] = sender_email
    message["To"] = to_email
    message["Subject"] = "Тестовое письмо от Евгения"
    message.set_content(
        "Привет! Это тестовое письмо.\n"
        "Если ты его получил(а), значит SMTP-скрипт работает."
    )

    with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
        server.login(sender_email, app_password)
        server.send_message(message)


if __name__ == "__main__":
    try:
        send_test_email()
        print("Письмо успешно отправлено.")
    except Exception as error:
        print("Ошибка при отправке письма.")
        print(error)
