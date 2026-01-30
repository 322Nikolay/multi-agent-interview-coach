from mistralai import Mistral
from config import MISTRAL_API_KEY

client = Mistral(api_key=MISTRAL_API_KEY)

def llm_chat(messages):
    response = client.chat.complete(
        model="mistral-large-latest",
        messages=messages,
        temperature=0
    )
    return response.choices[0].message.content.strip()
