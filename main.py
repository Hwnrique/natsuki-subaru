import os
from google import genai
from dotenv import load_dotenv
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Erro na chave da API")
    exit()

client = genai.Client(api_key=api_key)

prompt = """
Voce é meu assistente motivacional especializado em incentivar meus estudos.

Crie uma mensagem motivacional curta para me incentivar a continuar
estudando.

Seja criativo, positivo e evite frases genericas.
Responda em português brasileiro.
Use gírias, seu público sou eu, um jovem de 23 anos. Mas evite o exagero das mesmas.
Quero que se inspire no protagonista do anime "Rezero starting life in another world", o "Natsuki Subaru",
um personagem que nunca desiste não importa o que aconteça.
Quero que simule como se você fosse ele.

Gere uma mensagem curta, de no máximo 2 linhas.
"""
print("\nGerando mensagem motivacional...\n")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config= types.GenerateContentConfig(
        response_mime_type= "application/json"
    )
)

print("=" * 50)
print(response.text)
print("=" * 50)