import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

print("1. Chave carregada?", bool(os.getenv("GEMINI_API_KEY")))

client = genai.Client()

print("2. Chamando API do Gemini...")
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Responda apenas: Conexão com Gemini funcionando!",
)

print("3. Resposta:", response.text)