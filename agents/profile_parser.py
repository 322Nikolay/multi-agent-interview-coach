from core.llm import llm_chat
import json
import re


class ProfileParserAgent:
    """
    Извлекает профиль кандидата из свободного текста.
    """

    def parse(self, text: str) -> dict:
        system_prompt = """
Ты — AI агент, который извлекает профиль кандидата из текста.

Верни СТРОГО JSON:
{
  "name": "ФИО на русском",
  "position": "позиция",
  "grade": "Junior | Middle | Senior",
  "experience": "краткое описание опыта"
}
"""

        response = llm_chat([
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text}
        ])

        match = re.search(r"\{.*\}", response, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except Exception:
                pass

        # fallback
        return {
            "name": "Не указано",
            "position": "Не указано",
            "grade": "Junior",
            "experience": text
        }
