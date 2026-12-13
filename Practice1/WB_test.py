from Practice1.bot import get_response

tests = {
    "Привет!": "Здравствуйте!",
    "Сколько стоит обучение?": "Стоимость обучения",
    "Где вы находитесь?": "адрес",
    "Какой у вас телефон?": "Телефон",
    "Пока": "До свидания",
    "Абракадабра": "Извините",
}

for question, expected in tests.items():
    answer = get_response(question)
    status = "OK" if expected.lower() in answer.lower() else "FAIL"
    print(f"[{status}] {question!r} -> {answer}")