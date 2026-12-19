import os
import requests

NAME = "АІДА"
TIMEOUT = 30
LAST_TOKEN_COUNT = 0


def load_env(path=".env"):
    if not os.path.exists(path):
        return
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                name, value = line.split("=", 1)
                os.environ.setdefault(name.strip(), value.strip())


load_env()

API_BASE = os.environ.get(
    "GEMINI_API_BASE",
    "https://generativelanguage.googleapis.com"
)
API_KEY = os.environ.get("GEMINI_API_KEY", "")
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")


def ask_ai_mock(prompt):
    global LAST_TOKEN_COUNT
    LAST_TOKEN_COUNT = 0
    return "(тестова відповідь) Я зараз без мережі, але уяви, що я відповів."


def explain_error(response):
    code = response.status_code
    if code in {400, 401, 403}:
        return "Проблема з ключем API."
    if code == 404:
        return "Модель не знайдено. Перевір GEMINI_MODEL."
    if code == 429:
        return "Ліміт вичерпано. Спробуй пізніше."
    return f"Сервер повернув помилку {code}"


def extract_text(data):
    return data["candidates"][0]["content"]["parts"][0]["text"]


def ask_ai(prompt):
    global LAST_TOKEN_COUNT
    LAST_TOKEN_COUNT = 0

    if not API_KEY:
        return ask_ai_mock(prompt)

    url = f"{API_BASE}/v1beta/models/{MODEL}:generateContent"

    headers = {
        "x-goog-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    body = {
        "contents": [
            {
                "role": "user",
                "parts": [{"text": prompt}]
            }
        ]
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=body,
            timeout=TIMEOUT
        )
    except requests.RequestException:
        return ask_ai_mock(prompt)

    if response.status_code != 200:
        return explain_error(response)

    try:
        data = response.json()
        LAST_TOKEN_COUNT = data.get(
            "usageMetadata", {}
        ).get("totalTokenCount", 0)

        return extract_text(data)

    except (KeyError, IndexError, ValueError):
        return "Модель не повернула текст. Спробуй інакше."


def ask_ai_role(prompt, role):
    new_prompt = f"Ти — {role}. {prompt}"
    return ask_ai(new_prompt)


def ask_ai_short(prompt):
    new_prompt = (
        prompt +
        " Відповідай коротко, не більше ніж двома реченнями."
    )
    return ask_ai(new_prompt)


print(f"{NAME}: Привіт! Я твій асистент.")

while True:
    print("\nОбери режим:")
    print("1 — Звичайна відповідь")
    print("2 — Відповідь у певній ролі")
    print("3 — Коротка відповідь")
    print("4 — Вихід")

    choice = input("Твій вибір: ")

    if choice == "4":
        print(f"{NAME}: До зустрічі!")
        break

    if choice not in {"1", "2", "3"}:
        print("Неправильний вибір.")
        continue

    prompt = input("Твоє запитання: ")

    if choice == "1":
        answer = ask_ai(prompt)

    elif choice == "2":
        role = input("Введи роль асистента: ")
        answer = ask_ai_role(prompt, role)

    else:
        answer = ask_ai_short(prompt)

    print(f"\n{NAME}: {answer}")

    if API_KEY and LAST_TOKEN_COUNT:
        print(f"Використано токенів: {LAST_TOKEN_COUNT}")
    else:
        print("Кількість токенів недоступна.")