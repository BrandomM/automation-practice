# Backend para la práctica de automatización para actividades de Evaluación y Análisis de Chats (Python + FastAPI)

Este backend expone servicios para:

Validar y calificar preguntas abiertas con feedback personalizado.
Analizar transcripciones de chats de un contact center, detectando patrones de error, necesidades formativas y acciones recomendadas.

## Tecnologías principales:

-Python

-FastAPI

-SQLAlchemy

-PostgreSQL

-OpenAI API (NLP/LLM)

-Uvicorn (ASGI server)


## Características

Endpoints REST para ambos flujos (evaluación y análisis de chat).
Integración con OpenAI para generación de score, feedback y clasificación de errores.
Persistencia de resultados y trazabilidad en PostgreSQL.
Validación de entrada/salida con Pydantic.
Configuración por variables de entorno.
Estructura modular, lista para despliegue.