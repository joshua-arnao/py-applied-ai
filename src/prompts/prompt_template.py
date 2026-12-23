from dotenv import load_dotenv

from openai import OpenAI

load_dotenv()

agent = OpenAI()

def create_code_analysis_promt(
        code: str,
        language: str,
        detail_level: str = "medium"
) -> str:
    levels = {
        "basic": "Identifica solo bugs criticos",
        "medium": "Identifica bugs critico, sugiera mejorasde rendimeinto y legibilidad",
        "expert": "Analisis completo: bugs, seguridad, rendimeinto, patrones de diseño"
    }
    return f"""
    Analiza el siguiente código {code}.
    Nivel de análisis requerido: {levels.get(detail_level), levels["medium"]}
    Lenguaje: {language}
    """

def run_prompt_template():
    example_code = """
    public class ValidadorPedidos {
        public static double calcularPromedioConDescuento(int[] precios, String codigoPromo) { 
            int suma = 0;
            ArrayIndexOutOfBoundsException)
                for (int i = 0; i <= precios.length; i++) {
                    suma += precios[i];
                }

                double promedio = suma / precios.length;

                if (codigoPromo == "DESC10") {
                    promedio = promedio * 0.90;
                }

                return promedio;
        }
    }
    """

    prompt = create_code_analysis_promt(
        code=example_code,
        language="java",
        detail_level="medium"
    )
    response = agent.chat.completions.create(
        model="gpt-6-luna",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print(f"Rpta prompt template: {response.choices[0].message.content}")