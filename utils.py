
from datetime import datetime


def get_time():
    return datetime.now().strftime("%H:%M:%S")


def get_date():
    return datetime.now().strftime("%Y-%m-%d")


def clean_text(text):
    return text.strip()


def is_exit_command(text):
    return text.lower().strip() in [
        "خروج",
        "exit",
        "quit"
    ]


def format_message(role, content):
    return {
        "role": role,
        "content": content
    }
  
