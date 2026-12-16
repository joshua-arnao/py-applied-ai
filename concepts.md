# IA APLICADA VS MACHINE LEARNING
## CUADRO COMPARTIVO

| MACHINE LEARNING | IA APLICADA |
|:-----------------|:------------|
| Entrenar modelos | Usar Modelos |
| TensorFlow | OpenAP, API, otros |
| PyTorch | LangChain |
| Datasets, Epochs | Embeddings, RAG, Agentes |
| Tiempo: Meses Costo: Miles de dólares Pefil: Profesional o cientfico | Tiempo: Días Costo: Pocos dólares Pefil: Dev, Ingenieros|

> Machine learning, permite entrar los modelos

## LIMITES DE USO
- Token Limits: Cuanto texto puedes enviar/procesar.
- Request Limits: Cuántas veces puedes llamar a la API.
- Batch queue limits: cuanto puedes procesar en trabajos en lote.

TPM: Tokens per minute
RPM: Request per minute - peticiones
RPD: Request per Day - peticiones
TPD: Token per Day


## CONTEXT WINDOWS
Es la cantidad máxima de Tokens que el modelo puede "recordar" o procesar en una sola interacción:

- Prompt
- El contexto
- La respuesta del modelo

## PROMPT
Un prompt es una especificación de entrada que guía el comportamiento de un modelo para producir un resultado determinado.

prompt(Entrada + Instrucciones + Contexto) -> Módelo -> Salida

### COMPONENTES DE UN PROMPT
- Objetivo claro: Lo que queremos lograr
- Contexto: información relevante para mejorar la respuesta
- Restricciones: Longitud, formato, tono, etc
- Formato de salida: JSON, lista, código, etc

#### ROLES PROMPTS:
- System: Es la personalidad o contrato con la IA, Es el de mayor jerarquía.
- User: Lo que envía el usuario humano(texto, imágenes, documentos, etc).
- Assistant: Las respuestas previas de la IA. Se usa para pre-cargar respuesta.

### ESTRUCTURA DE UN PROMPT
- Rol
- Tarea
- Contexto
- Restricciones
- Formato de salida

## TÉCNICAS DE PROMPTING
### ZERO-SHOT
ES una técnia la cual no se le pasa ejemplos y se confía en el conocimiento del modelo. se usa en:
- Tareas simples
- Cuando el modelo ya "sabe"
- Ahorrar tokens

### FEW-SHOT
Es una técnica que agre ejemplos a la petición para guiar al modelo como respoder(se entrena el comportamiento exacto del modelo). Aprende patronos y se usa en:
- Cuando quieres un formato especifico
- En clasificaciones, parsing, transformación de datos

### CHAIN OF THOUGHT(CoT)
Es cuando haces que el modelo razone paso a paso en lugar de responder de forma directa. Descompone el problema internamente. Se usa en:
- Problemas complejos
- Mátematicas, lógica, decisiones
- Debugging
> Está técnica es un poco mas costosa

### PROMPT TEMPLATING
Es cuando se crean plantillas reutilizables para tus prompts. Son prompts dinámicos. Se usa en:
- APIs
- Automatización
- Productos con IA

## FUNCTION CALLING
Es la capacidad de los modelos de IA para elegir y llamar funciones de tu sistema pasando datos estrucutrados. Se convierte en un orquestador de acciones.

