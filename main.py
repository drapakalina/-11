import random
NAME = "Єва"
STYLE = "спокійний"
GREETINGS = [
    "Привіт-привіт! Мені приємно!",
    "Ось і ти! Без розмови було нудно.",
    "Вітаю! Допомога вже в дорозі.",
]
MOTIVATION = [
    "Кожен експерт колись був новачком. Ти вже на шляху!",
    "Помилка — це не провал, а підказка. Спробуй ще раз!",
    "Маленький крок щодня — і за місяць ти не впізнаєш себе.",
]
JOKES = [
    "Баг — це не помилка, а фішка!",
    "Чому програмісти люблять темну тему? Світло притягує баги!",
]
ADVICE = [
    "Завжди вір у себе та свої сили!",
    "Не бійся помилятися, адже на помилках навчаються.",
    "Цінуй кожну мить і насолоджуйся життям!"
]
MOVIE = [
    "«Гаррі Поттер» — фентезійна історія про магію та дружбу.",
    "«Думками навиворіт» — мультфільм про емоції.",
    "«Пригоди Паддінгтона» — добра та весела історія."
]
SONG = [
    "Taylor Swift — Shake It Off.",
    "The Weeknd — Blinding Lights.",
    "Imagine Dragons — Believer."
]



def get_response(user_text):
    text = user_text.lower()

    if "привіт" in text:
        return random.choice(GREETINGS)
    if "як справи" in text:
        return "Працює без перерв. А в тебе як?"
    if "мотив" in text:
        return random.choice(MOTIVATION)
    if "порад" in text:
        return random.choice(ADVICE)
    if "фільм" in text:
        return random.choice(MOVIE)
    if "піс" in text:
        return random.choice(SONG)
    if "жарт" in text:
        return random.choice(JOKES)
    return "Цього я ще не вчив, навчи мене!"


def main():
    print(f"{NAME}: Привіт! Я твій {STYLE} помічник.")
    print("(напиши «вихід», щоб завершити)")
    while True:
        user_text = input("Ти: ")

        if user_text.lower == "вихід":
            print(f"{NAME}: Ну лан, єс чо то пиши")
            break
        print(f"{NAME}: {get_response(user_text)}")

if __name__ == "__main__":
    main()
