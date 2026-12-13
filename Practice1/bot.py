import re

INTENTS = {
    "greeting": {
        "keywords": ["привет", "здравствуй", "добрый день", "добрый вечер", "хай"],
        "response": "Здравствуйте! Я бот учебного центра «Знание». Чем могу помочь?"
    },
    "schedule": {
        "keywords": ["расписание", "занятия", "график", "когда учиться"],
        "response": "Занятия проходят пн–пт с 9:00 до 20:00. Уточните группу, и я подскажу точное время."
    },
    "price": {
        "keywords": ["стоимость", "цена", "оплата", "сколько стоит", "сколько"],
        "response": "Стоимость обучения: базовый курс — 15 000 ₽, продвинутый — 25 000 ₽."
    },
    "address": {
        "keywords": ["адрес", "где находитесь", "как добраться", "местоположение"],
        "response": "Мы находимся по адресу: г. Москва, ул. Примерная, д. 10, офис 205."
    },
    "contacts": {
        "keywords": ["телефон", "контакты", "почта", "email", "связаться"],
        "response": "Телефон: +7 (999) 123-45-67, email: info@znanie.ru"
    },
    "documents": {
        "keywords": ["документы", "поступление", "заявление", "приём"],
        "response": "Для поступления нужны: паспорт, аттестат и заявление. Приём — пн–пт с 10:00 до 18:00."
    },
    "goodbye": {
        "keywords": ["пока", "до свидания", "прощай", "всего доброго"],
        "response": "До свидания! Будем рады видеть вас снова."
    }
}

FALLBACK = "Извините, я не понял вопрос. Попробуйте спросить о расписании, стоимости, адресе или контактах."


def normalize(text: str) -> str:
    """Приводим текст к нижнему регистру и убираем лишние символы."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)
    return text


def detect_intent(text: str) -> str | None:
    """Определяем намерение по ключевым словам."""
    text = normalize(text)
    for intent, data in INTENTS.items():
        for kw in data["keywords"]:
            if kw in text:
                return intent
    return None


def get_response(text: str) -> str:
    """Возвращаем ответ на основе распознанного намерения."""
    intent = detect_intent(text)
    if intent:
        return INTENTS[intent]["response"]
    return FALLBACK


def run_bot():
    print("Бот учебного центра «Синергия» запущен. Зайдайте вопрос или введите 'выход' для завершения.\n")
    while True:
        user_input = input("Вы: ")
        if normalize(user_input) in ("выход", "exit", "quit"):
            print("Бот: До свидания!")
            break
        print("Бот:", get_response(user_input))


if __name__ == "__main__":
    run_bot()