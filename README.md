# Análisis de Sentimientos y Resumen con LLM

Este proyecto es una herramienta de análisis de opiniones que procesa comentarios de clientes almacenados en una base de datos SQLite. Utiliza modelos de procesamiento de lenguaje natural (NLP) para clasificar los sentimientos y un Modelo de Lenguaje Grande (LLM) para generar resúmenes ejecutivos y sugerencias de mejora.

## Características

*   **Clasificación de Sentimientos**: Utiliza el modelo `distilbert-base-uncased-finetuned-sst-2-english` de Hugging Face para clasificar comentarios como "Positivos" o "Negativos" con alta precisión.
*   **Análisis Estadístico**: Genera métricas clave sobre la distribución de sentimientos.
*   **Resumen Inteligente**: Se integra con LLMs (vía OpenRouter/OpenAI) para leer los comentarios y generar un resumen cualitativo.
*   **Sugerencias de Mejora**: El LLM identifica patrones en los comentarios negativos y propone acciones concretas.
*   **Base de Datos SQLite**: Almacenamiento local ligero y eficiente para los comentarios.

## Estructura del Proyecto

```
sentiment-analysis-llm/
├── data/                   # Base de datos SQLite (comments.db)
├── src/
│   ├── analysis/           # Lógica de estadísticas
│   ├── database/           # Gestión de conexión a BD
│   ├── models/             # Modelos de IA (Clasificador y LLM)
│   ├── config.py           # Configuración del proyecto
│   └── main.py             # Punto de entrada principal
├── seed_db.py              # Script para poblar la BD con datos de prueba
├── requirements.txt        # Dependencias del proyecto
└── .env                    # Variables de entorno (API Keys)
```

## Instalación

1.  **Clonar el repositorio**:
    ```bash
    git clone <url-del-repo>
    cd sentiment-analysis-llm
    ```

2.  **Crear un entorno virtual** (opcional pero recomendado):
    ```bash
    python -m venv venv
    # En Windows:
    .\venv\Scripts\activate
    # En Mac/Linux:
    source venv/bin/activate
    ```

3.  **Instalar dependencias**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configurar variables de entorno**:
    Crea un archivo `.env` en la raíz del proyecto y agrega tu API Key (OpenAI u OpenRouter):
    ```ini
    OPENAI_API_KEY=tu_api_key_aqui
    # Opcional: Cambiar URL base si usas OpenRouter
    OPENAI_BASE_URL=https://openrouter.ai/api/v1
    ```

## Uso

1.  **Preparar la Base de Datos**:
    Si es la primera vez, ejecuta el script para crear la tabla e insertar datos de prueba en español:
    ```bash
    python seed_db.py
    ```

2.  **Ejecutar la Aplicación Web (Frontend)**:
    Para ver el dashboard interactivo en tu navegador:
    ```bash
    streamlit run src/app.py
    ```

3.  **Ejecutar en Consola (Opcional)**:
    Si prefieres solo ver el output en la terminal:
    ```bash
    python -m src.main
    ```

## Ejemplo de Salida (Consola)

```text
Iniciando Pipeline de Análisis de Sentimientos...
Se cargaron 10 comentarios de la base de datos.
...
RESULTADOS
==============================
Total de Comentarios: 10
Comentarios Positivos: 5 (50.00%)
Comentarios Negativos: 5 (50.00%)
...
```

## Tecnologías

*   **Frontend**: Streamlit 🎈
*   **NLP**: Hugging Face Transformers (DistilBERT)
*   **LLM**: OpenAI API / OpenRouter
*   **Backend**: Python 3.8+
*   **Datos**: SQLite, Pandas