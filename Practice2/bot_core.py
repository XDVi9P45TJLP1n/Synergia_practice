import json
import os
from sentence_transformers import SentenceTransformer, util

class SynergyAIAssistant:
    def __init__(self, kb_path=None):
        # Если путь не передан, ищем файл рядом с самим скриптом
        if kb_path is None:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            kb_path = os.path.join(current_dir, 'knowledge_base.json')
        
        # Проверка: существует ли файл
        if not os.path.exists(kb_path):
            raise FileNotFoundError(f"Не найден файл базы знаний по пути: {kb_path}")

        with open(kb_path, 'r', encoding='utf-8') as f:
            self.knowledge_base = json.load(f)
        
        print("Загрузка NLP-модели (при первом запуске скачается ~40 МБ)...")
        self.model = SentenceTransformer('cointegrated/rubert-tiny2')
        
        self.kb_questions = [item['question'] for item in self.knowledge_base]
        self.kb_embeddings = self.model.encode(self.kb_questions, convert_to_tensor=True)

    def get_response(self, user_query, threshold=0.6):
        # ... (остальной код функции get_response остается без изменений)
        query_embedding = self.model.encode(user_query, convert_to_tensor=True)
        cos_scores = util.cos_sim(query_embedding, self.kb_embeddings)[0]
        
        best_score = float(cos_scores.max())
        best_idx = int(cos_scores.argmax())
        
        if best_score >= threshold:
            return self.knowledge_base[best_idx]['answer']
        else:
            return "Извините, я не совсем понял вопрос. Пожалуйста, переформулируйте или обратитесь в техподдержку."

# Блок для локального тестирования
if __name__ == "__main__":
    bot = SynergyAIAssistant()
    print("\nБот Синергии готов к работе (для выхода напишите 'exit')\n")
    while True:
        user_input = input("Студент: ")
        if user_input.lower() in ['exit', 'выход']:
            break
        response = bot.get_response(user_input)
        print(f"Бот: {response}\n")