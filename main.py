import random
import time
from datetime import datetime

NAME = "Єва"
DELAY = 0.02

TOPICS = {
    "exit": ["папа", "бувай", "стоп", "вихід"],
    "help": ["help", "що вмієш", "допомога"],
    "greeting": ["привіт", "вітаю", "добрий день"],
    "time": ["котра година", "скільки часу", "час"],
    "joke": ["жарт", "анекдот", "пожартуй"],
    "quote": ["цитата", "мудрість", "порада"],
    "weather": ["погода", "дощ", "сонце"],
    "movie": ["кіно", "фільм", "мультфільм", "подивитися"],
    "food": ["їжа", "їсти", "страва", "смачно"],
}

GREETINGS = {
    "бадьорий": ["Привіт! Починаємо?", "Вітаю! Вперед до справ!"],
    "спокійний": ["Привіт, я слухаю.", "Добрий день!"],
    "Веселий": ["Хей-Хей! Привіт!", "Вітаю! Анекдот?"],
}

JOKES = [
    "Баг — це не помилка, а фішка!",
    "Чому програмісти люблять темну тему? Світло притягує баги!",
]

QUOTES = [
    "Помилка — це не провал, а підказка.",
    "Маленький крок щодня — це вже рух уперед."
]

WEATHER = ["Сонячно, +22", "Хмарно, +16", "Дощ, +12"]

MOVIES = [
    "Раджу подивитися Гаррі Поттера!",
    "Подивись мультфільм Думками навиворіт!",
    "Раджу фільм Пригоди Паддінгтона!"
]

FOOD = [
    "Спробуй піцу, це дуже смачно!",
    "Можна приготувати пасту з сиром!",
    "Раджу скуштувати домашні млинці!"
]

MOOD = random.choice(list(GREETINGS))

def say(text):
    print(f"{NAME}: ", end="")
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(DELAY)
    print()

def analyze(user_text):
    text = user_text.lower()
    for topic, words in TOPICS.items():
        for word in words:
            if word in text:
                return topic
    return "unknown"

def do_greeting():
    return random.choice(GREETINGS[MOOD])

def do_time():
    return "Зараз " + datetime.now().strftime("%H:%M")

def do_joke():
    return random.choice(JOKES)

def do_quote():
    return random.choice(QUOTES)

def do_weather():
    return "Навчальний прогноз: " + random.choice(WEATHER)

def do_movie():
    return random.choice(MOVIES)

def do_food():
    return random.choice(FOOD)

def do_help():
    return "Вмію: привіт, час, жарт, цитата, погода, кіно, їжа, вихід."

ACTIONS = {
    "greeting": do_greeting,
    "time": do_time,
    "joke": do_joke,
    "quote": do_quote,
    "weather": do_weather,
    "movie": do_movie,
    "food": do_food,
    "help": do_help,
}

def main():
    say(f"Привіт! Я {NAME}, настрій дня {MOOD}.")
    say("Напиши <<допомога>>, щоб побачити команди.")

    while True:
        user_text = input("Ти: ")
        topic = analyze(user_text)

        if topic == "exit":
            say("До зустрічі!")
            break

        action = ACTIONS.get(topic)

        if action:
            say(action())
        else:
            say("Цього я ще не вмію. Напиши <<допомога>>.")

if __name__ == "__main__":
    main()

# Кінець програми
