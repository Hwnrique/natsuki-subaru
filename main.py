import os
import time

from google import genai
from dotenv import load_dotenv
from winotify import Notification, audio

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Erro na chave da API")
    exit()

client = genai.Client(api_key=api_key)

intervalo = 60 * 60

projeto = os.path.dirname(os.path.abspath(__file__))
imagem = os.path.join(projeto, "images", "subaru.jpg")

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

def gerar_mensagem():
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text.strip()

def notificar(mensagem):
    notificacao = Notification(
        app_id="Subaru",
        title="Motivação do momento",
        icon=imagem,
        msg=mensagem,
        duration="long",
    )
    notificacao.set_audio(audio.Default, loop=False)
    notificacao.show()

def main():
        print("Rodando...")
        while True:
            try:
                notificar(gerar_mensagem())
                print("Notificação enviada")
            except Exception as erro:
                print(f"Erro: {erro}")
            time.sleep(intervalo)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nEncerrado")