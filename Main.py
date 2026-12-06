
import os
from openai import OpenAI

import config
import memory
import utils
import personality


API_KEY = os.getenv("OPENAI_API_KEY")

if not API_KEY:
    print("خطا: کلید API تنظیم نشده است.")
    raise SystemExit

client = OpenAI(api_key=API_KEY)

messages = [
    {
        "role": "system",
        "content": personality.get_system_prompt()
    }
]

messages.extend(memory.load_memory())


def chat(user_text):
    messages.append(
        utils.format_message("user", user_text)
    )

    try:
        response = client.responses.create(
            model=config.MODEL_NAME,
            input=messages
        )

        answer = response.output_text

        messages.append(
            utils.format_message("assistant", answer)
        )

        memory.save_memory(messages[1:])

        return answer

    except Exception as error:
        messages.pop()
        return f"خطا در ارتباط با هوش مصنوعی: {error}"


def main():
    print("=" * 40)
    print("             Simon AI")
    print("        هوش مصنوعی سایمون")
    print("=" * 40)

    print(personality.get_greeting())
    print("زمان اجرا:", utils.get_time())
    print("برای خروج بنویس: خروج")

    while True:
        user_text = utils.clean_text(
            input("\nتو: ")
        )

        if utils.is_exit_command(user_text):
            print("سایمون: خداحافظ!")
            break

        if not user_text:
            continue

        answer = chat(user_text)
        print("\nسایمون:", answer)


if __name__ == "__main__":
    main()
  
