"""
Proyecto: CLI Chatbot
"""
import os
from dotenv import load_dotenv

from openai import OpenAI

load_dotenv()
model = os.getenv("OPENAI_MODEL")

SYSTEM_PROMPT = """
Eres un asistente técnico experto en Python e IA.
Eres directo, usas ejemplos de código cuando es relevante,
y respondes en el mismo idioma que el usuario.
Si no sabes algo, lo dices honestamente.
"""

INPUT_COST = 0.15
OUTPUT_COST = 0.60


class Chatbot:
    """Clase de chatbot"""

    def __init__(self, system_prompt: str = SYSTEM_PROMPT):
        self.client = OpenAI()
        self.model = model

        self.history: list[dict] = [
            {
                "role": "system",
                "content": system_prompt
            }
        ]
        self.total_tokens = 0
        self.total_cost = 0.0

    def chat(self, user_messaage: str) -> str:
        """Ennvía mensaje y obtiene respuesta manteniedo el historia"""
        self.history.append({
            "role": "user",
            "content": user_messaage
        })

        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.history,
            max_completion_tokens=1000,
            temperature=1
        )

        response_message = response.choices[0].message.content

        self.history.append({
            "role": "assistant",
            "content": response_message
        })

        self.__update_cost(response.usage)

        return response_message

    def __update_cost(self, usage) -> None:
        """Calcula y acumula el costo de la llamada"""
        input_cost = (usage.prompt_tokens / 1_000_000) * INPUT_COST
        output_cost = (usage.completion_tokens / 1_000_000) * OUTPUT_COST

        self.total_tokens += usage.total_tokens
        self.total_cost += input_cost + output_cost

    def show_stats(self) -> None:
        """Muestra valores de los tokens gastados"""
        print(f"\n{'-'*40}")
        print("Sesión terminada")
        print(f"Tokens usados: {self.total_tokens}")
        print(f"Costo Total: USD {self.total_cost:.4f}")
        print(f"Turnos {len(self.history) // 2}")
        print(f"\n{"-"*40}")


def main():
    """Función principal"""
    print("╔══════════════════════════════════════╗")
    print("║      Python IA Aplicada - Chatbot    ║")
    print("║  Escribe 'quit' o Ctrl+C para salir  ║")
    print("╚══════════════════════════════════════╝")

    bot = Chatbot()

    try:
        while True:
            try:
                user_input = input("\nTú: ").strip()
            except EOFError:
                break

            if not user_input:
                continue

            if user_input.lower() in ("quit", "exist", "salir"):
                break

            if user_input.lower() in ("/stats"):
                bot.show_stats()
                continue

            if user_input.lower() in ("/reset"):
                bot.history = [bot.history[0]]
                print("Historial Borrado. Nueva conversación inciada\n")
                continue

            print("\nAI: ", end="", flush=True)

            try:
                response = bot.chat(user_input)
                print(response)

                print(
                    f"\nTokens acumulados: {bot.total_tokens} | Cost: USD {bot.total_cost:.4f}")
            except Exception as e:
                print(f"Error: {e}\n")

    except KeyboardInterrupt:
        print("\n")

    finally:
        bot.show_stats
        print("Hasta Pronto!")


if __name__ == '__main__':
    main()
