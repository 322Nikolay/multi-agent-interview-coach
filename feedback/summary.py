from core.llm import llm_chat


class FeedbackGenerator:
    """
    Генерирует ЧЕЛОВЕЧЕСКИЙ текстовый фидбэк.
    Без JSON, без таблиц — обычный текст.
    """

    def generate(self, participant_name: str, memory_context: dict) -> str:
        system_prompt = """
Ты — опытный технический интервьюер.

Сформируй КОРОТКИЙ, СТРУКТУРИРОВАННЫЙ текстовый фидбэк по кандидату.
Объём — компактный, без избыточных разделов и повторов.

НЕ используй таблицы.
Пиши обычным связным текстом.

ОБЯЗАТЕЛЬНО:
- Укажи уровень кандидата и итоговую рекомендацию.
- Дай числовые оценки (0–10) по категориям:
  Technical Knowledge, Practical Experience, Communication, Confidence.
- Посчитай общий балл (0–100).

ФОРМАТ ОТВЕТА:

Фидбэк по кандидату <Имя>

Краткий общий вывод:
В 5–7 предложениях опиши уровень кандидата, сильные и слабые стороны, 
насколько ответы были конкретными и убедительными, 
и можно ли рекомендовать кандидата дальше.

Оценки:
Technical Knowledge: X/10  
Practical Experience: X/10  
Communication: X/10  
Confidence: X/10  
Общий балл: XX/100

Итоговая рекомендация:
Одно предложение (Hire / No Hire / Strong Hire) с кратким обоснованием.

Пиши строго по делу, как в реальном интервью-отчёте.

"""

        user_prompt = f"""
Кандидат: {participant_name}

Контекст интервью:
{memory_context}
"""

        response = llm_chat([
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ])

        return response
