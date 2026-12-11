from dotenv import load_dotenv

from openai import OpenAI, AuthenticationError, RateLimitError, APIConnectionError

load_dotenv()


def call_ai(question: str) -> tuple[str, object]:
    """Función para llamar a la API OpenAI y devolver texto y uso de tokens"""
    client = OpenAI()

    try:
        response = client.chat.completions.create(
            model='gpt-4o-mini',
            messages=[
                {
                    'role': 'user',
                    'content': question
                }
            ],
            max_tokens=500,
            temperature=0.7  # 0: Determinsita, 1: Creativo, 2:caótico
        )

        text = response.choices[0].message.content
        usage = response.usage

        return text, usage

    except AuthenticationError:
        print('APILEY invalido. Revisa tu aarchivo .env')
        raise SystemExit(1)

    except RateLimitError:
        print('Demasiadas peticiones. Espera un mometo')
        raise

    except APIConnectionError:
        print('Sin conexión a la API. Revisa tu conexión a internet')

    except Exception as e:
        print(f'Error inesperado: {type(e).__name__}: {e}')
        raise SystemExit(1)


if __name__ == '__main__':
    text_response, use_tokens = call_ai('¿Cuál es la cápital de Perú?')
    print(f'Respuesta AI: {text_response}')
    print('\n---USO DE TOKENS------')
    print(f'Tokens de entrada: {use_tokens.prompt_tokens}')
    print(f'Tokens de salida: {use_tokens.completion_tokens}')
    print('----------------------')
    const_input = (use_tokens.prompt_tokens / 1_000_000) * 0.15
    cost_output = (use_tokens.completion_tokens / 1_000_000) * 0.60
    print(
        f'Total tokens: {use_tokens.total_tokens} Costo estimado: ${const_input + cost_output:.6f}')
