from huggingface_hub import login
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, pipeline
import torch
import cmd
import re
import requests
from bs4 import BeautifulSoup

# Авторизация
login(token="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")

# Проверяем CUDA
print("CUDA доступен:", torch.cuda.is_available())

# Проверка подключения к интернету
def check_internet_connection():
    try:
        response = requests.get("http://www.google.com", timeout=5)
        return True
    except requests.ConnectionError:
        return False

# Поиск информации в интернете
def search_web(query):
    try:
        url = f"https://www.google.com/search?q={query}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        search_results = soup.find_all('div', class_='tF2Cxc')
        results = []
        for result in search_results[:3]:  # Берём первые три результата
            link_tag = result.find('a')
            if link_tag and 'href' in link_tag.attrs:
                link = link_tag['href']
            else:
                link = "Ссылка недоступна"
            title_tag = result.find('h3')
            title = title_tag.text if title_tag else "Без названия"
            results.append(f"{title}: {link}")
        return "\n".join(results)
    except Exception as e:
        return f"Ошибка при поиске в интернете: {e}"

# Имя модели
model_name = "mistralai/Mistral-7B-v0.1"

# Загружаем токенайзер
tokenizer = AutoTokenizer.from_pretrained(model_name)

# Конфигурация квантизации
quantization_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_compute_dtype=torch.float16,
    bnb_4bit_quant_type="nf4",
)

# Загружаем модель с квантизацией
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    quantization_config=quantization_config,
    device_map="auto",
)

# Создаём пайплайн для генерации текста с низкой температурой
pipe = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer,
    max_new_tokens=512,
    temperature=0.2,
    top_p=0.95,
    repetition_penalty=1.2,
    num_return_sequences=1,
)

# История диалога
dialogue_history = []

# Функция для добавления сообщения в историю
def add_to_history(role, message):
    dialogue_history.append({"role": role, "message": message})

# Функция для ответа на вопросы
def answer_question(question):
    try:
        internet_available = check_internet_connection()
        web_results = ""

        if internet_available:
            web_results = search_web(question)
            print(f"Найдено в интернете:\n{web_results}\n")

        if "как твои дела" in question.lower() or "как дела" in question.lower():
            prompt = f"""
            Ответь на вопрос "Как твои дела?" **строго одним предложением**: "Отлично, а у вас как?".
            """
        else:
            context = "\n".join([f"{entry['role']}: {entry['message']}" for entry in dialogue_history])
            additional_context = f"Дополнительная информация из интернета:\n{web_results}\n" if web_results else ""
            prompt = f"""
            Контекст предыдущего диалога:
            {context}

            {additional_context}

            Ответь на вопрос связным текстом с абзацами, но без нумерации, списков и лишних пробелов.
            Разделяй абзацы символом новой строки.
            Если не знаешь точного определения, ответь: "Я не знаю точного определения этого термина."
            Вопрос: {question}
            Ответ:
            """

        with torch.no_grad():
            result = pipe(prompt)

        # Извлекаем только чистый ответ
        answer = result[0]['generated_text'].strip()

        # Для вопроса "Как твои дела?" извлекаем только нужное предложение
        if "как твои дела" in question.lower() or "как дела" in question.lower():
            answer = "Отлично, а у вас как?"
        else:
            answer = re.sub(r'\s*\d+\.\s*', '', answer)
            answer = re.sub(r'\s+', ' ', answer)
            answer = re.sub(r'\n\s*\n', '\n\n', answer)

        # Добавляем вопрос и ответ в историю
        add_to_history("Вы", question)
        add_to_history("Mistral-7B", answer)

        return answer
    except Exception as e:
        return f"Произошла ошибка: {e}"

# Класс для интерфейса командной строки
class MistralCLI(cmd.Cmd):
    prompt = "Вы: "

    def default(self, line):
        if line.lower() in ['exit', 'quit', 'выход']:
            print("Выход...")
            return True
        answer = answer_question(line)
        print(f"Mistral-7B:\n{answer}")

    def do_exit(self, arg):
        print("Выход...")
        return True

# Запуск интерфейса
if __name__ == "__main__":
    print("Добро пожаловать в чат с Mistral-7B! Введите ваш вопрос или 'exit' для выхода.")
    MistralCLI().cmdloop()