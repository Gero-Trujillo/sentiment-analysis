import os
from dotenv import load_dotenv

# Obtener la ruta absoluta del directorio raíz del proyecto
# config.py está en src/, así que subimos un nivel
SRC_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SRC_DIR)

# Cargar .env desde la raíz
load_dotenv(os.path.join(PROJECT_ROOT, '.env'))

# Configuraciones para el proyecto de análisis de sentimientos

# Construir ruta absoluta a la base de datos
_db_path_env = os.getenv('DATABASE_PATH', 'data/comments.db')
if not os.path.isabs(_db_path_env):
    DATABASE_PATH = os.path.join(PROJECT_ROOT, _db_path_env)
else:
    DATABASE_PATH = _db_path_env

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
OPENAI_BASE_URL = os.getenv('OPENAI_BASE_URL', 'https://openrouter.ai/api/v1')
LLM_MODEL_NAME = os.getenv('LLM_MODEL_NAME', 'openai/gpt-3.5-turbo')
MODEL_NAME = 'distilbert-base-uncased-finetuned-sst-2-english'

# Agrega configuraciones adicionales si es necesario