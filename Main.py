
import os
from openai import OpenAI

# =========================
# SIMON AI
# =========================

API_KEY = os.getenv("OPENAI_API_KEY")

if not API_KEY:
    print("خطا: کلید API تنظیم نشده است.")
    raise SystemExit

client = OpenAI(api_key=API_KEY)

messages = [
    {
        "role": "system",
        "content": """
        تو Simon AI هستی.
        نام فارسی تو سایمون است.
        تو یک هوش مصنوعی فارسی زبان، دوستانه،
        خلاق، دقیق و باهوش هستی.
        همیشه با زبان کاربر پاسخ بده.
        """
    }
]

def chat(user_text):
    messages.append({
        "role": "user",
        "content": user_text
    })

    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=messages
        )

        answer = response.output_text

        messages.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    except Exception as error:
        messages.pop()
        return f"خطا در ارتباط: {error}"


def main():
    print("=" * 35)
    print("           Simon AI")
    print("       هوش مصنوعی سایمون")
    print("=" * 35)
    print("سلام! من سایمون هستم.")
    print("برای خروج بنویس: خروج")

    while True:
        try:
            user_text = input("\nتو: ").strip()

            if user_text == "خروج":
                print("سایمون: خداحافظ!")
                break

            if not user_text:
                continue

            answer = chat(user_text)
            print("\nسایمون:", answer)

        except KeyboardInterrupt:
            print("\nسایمون: خداحافظ!")
            break


if __name__ == "__main__":
    main()
  
