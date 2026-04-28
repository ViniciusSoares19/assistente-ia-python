from dotenv import load_dotenv
import os
from openai import OpenAI

# 🔑 Carrega variáveis do .env
load_dotenv()

# 🔐 Pega a chave da API de forma segura
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def gerar_resposta(prompt):
    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Você é um assistente útil."},
            {"role": "user", "content": prompt}
        ]
    )
    return resposta.choices[0].message.content


if __name__ == "__main__":
    entrada = input("Digite um texto: ")
    resultado = gerar_resposta(entrada)

    print("\nResposta da IA:\n")
    print(resultado)