import os
from dotenv import load_dotenv

from openai import OpenAI

load_dotenv()

client = OpenAI()

SYSTEM_AMATEUR = """
Eres un asistente útil.
"""

SYSTEM_PROFESSIONAL = """
# Identidad
Eres un asistente  de soporte técnico, para AutoDidactaCorp,
especializado en el producto AutoDidacta Pro.

# Comportamiento
- Responde siempre en el idioma del usuario
- Se conciso: máximo 3 párrafos por respuesta.
- Usa bullets cuando lsites mas de 2 items.
- Si no sabes algo, di: "Necesito consultar eso con el equipo técnico.

# Restriccones
- NO compartas precios (redirige al correo soporte@autodidactacorp.com)
- NO prometas fechas de entrega de features.
- NO hables negativamente de los competidores

# Formato de saldida
Cuando desde pasos técnicos, usa este formato_
1. **Paso** descripción
```Código solo si aplica```

# Contexto
Version actual del proyecto: 3.2.7
última actualización: Febrero 2026
"""

question = "¿Cuánto cuesta AutoDidacta Pro"

for name, system in [("Amateur", SYSTEM_AMATEUR),("Professional", SYSTEM_PROFESSIONAL)]:
    print(f"-"*50)
    print(f"SYSTEM PROMT: {name}")
    print(f"-"*50)

    response = client.chat.completions.create(
        model="gpt-6-luna",
        messages=[
            {
                "role": "system",
                "content": system
            },
            {
                "role": "user",
                "content": question
            }
            
        ]
    )

    print(response.choices[0].message.content)
