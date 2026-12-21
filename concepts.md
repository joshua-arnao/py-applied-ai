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

## RAG
Es una técnina que combina la generación de un texto de un LLM con la recuperación de información de una base de datos o un conjunto de coducmentos especificos y generar una respuesta usando esa información como **contexto**

### ¿QUÉ SIGNIFICA RAG?
#### R - Retrivial (Recuperación)
Busca y trae información relevante de una fuente externa.

#### A - Augmented (Aumentado)
El contexto del modelo se enriquece con esa información recuperada.

#### G - Generation (Generación)
Genera una respuesta en el lenguaje natural usando tanto el conocimiento previo así como fragmentos recuperados del contexto


### ¿QUÉ RESUELVE RAG?
Cuando no usamos RAG, lo modelos de lenguaje tienen los siguientes problema:
1. Fecha de corte: Solo saben lo que existe hasta cuando fueron entrenados.
2. Alucinaciones: Inventan respuestas.

RAG resuelve ambos problemas porque se basa en documentos reales y actualizados por nosotros en mayoría.

## SIMILITUD DE COSENO
Es una métrica utilizada para medir la semejanza entre dos vectores en un espacio multidimensional, calculando el coseno del ángulo formado entre ellos.

```
                                             n       
                                             ∑   Aℹ︎ Bℹ︎  
similitud(A, B) = cos(γ) =    A · B          i=1                    A₁ B₁ + A₂ B₂ + A₃ B₃
                          ------------- = ----------------- = ------------------------------------
                          ||A||  ||B||      n         n        √A₁² + A₂² + A₃²... + √B₁² + B₂² + B₃²...
                                            ∑  Aℹ²    ∑  Bℹ²
                                          √ i=1     √ i=1
                                           

```

### INTERPRETACIÓN DE LA SIMILITUD DE COSENOS

| Ángulo θ | cos(θ) | Significado |
|:---------|:-------|:-----------|
|    0°	   |    1	| Misma dirección (muy relacionados) |
|   90°    |    0	| Sin relación |
|   180°   |   -1	|  Opuestos |

Entonces: cerca de 1 = más relacionados, cerca de 0 = sin relación. La función devuelve un coseno por eso es de -1 a 1

> Si usamos `math.acos` si devuelve el ángulo 

## BASE DE DATOS VECTORIALES
Guarda el signidicado de los datos como coordenadas numéricas en un espacio multidimensional y busca similitud semántica.

### ¿COMO SE USAN?
Se usan para impulsar casos de uso de búsquedas vectoriales, como la búsqueda visual, semántica y multimodal. Se ha usado para modelos de IA generativa para crear agentes.

### BASES DE DATOS VECTORIALES
Picone, Chroma, Milvus, Pgvectos, Weaviate 

#### CHROMADB
Base de datos diseñada para almacenar, orgnizar y buscar vectores numéricos(embeddings) junto con el texto y metadata que se originó.

- ALGORITMO HNSW
HNSW, Hierarchical Navigable Small World. Organiza los vectore en una estrucutra de grafo jerárquico, permitiendo encontrar los vectores mas similares sin comparar contra tods los existentes. Eso lo hace rápido
- CONCEPTOS IMPORTANTES
    - **Collection**: Unidad principal equivalente a una tabla SQL.
    - **Docuement**: El texto original del chunk.
    - **Embeddings**: El vector numérico que representa el significado del documento.
    - **Metada**: Información adicional que acompaña a cada documento.
