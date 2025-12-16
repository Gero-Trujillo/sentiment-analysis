import openai
from src.config import OPENAI_API_KEY, OPENAI_BASE_URL, LLM_MODEL_NAME

class LlmSummarizer:
    def __init__(self):
        if OPENAI_API_KEY and OPENAI_API_KEY != 'your_openai_api_key_here':
            self.client = openai.OpenAI(
                api_key=OPENAI_API_KEY,
                base_url=OPENAI_BASE_URL,
                default_headers={
                    "HTTP-Referer": "https://github.com/sentiment-analysis-llm", # Placeholder
                    "X-Title": "Sentiment Analysis LLM"
                }
            )
        else:
            self.client = None
            print("Advertencia: OPENAI_API_KEY no encontrada o inválida. Las funciones de LLM estarán deshabilitadas.")

    def generate_summary_and_suggestions(self, comments):
        if not self.client:
            return "LLM no configurado. Por favor configura OPENAI_API_KEY en .env", "LLM no configurado."

        # Preparar el texto para el LLM
        # Tomaremos una muestra si hay demasiados comentarios para que quepan en el contexto
        text_to_summarize = "\n".join([f"- {c['comment']} ({c['sentiment']})" for c in comments[:50]])
        
        prompt = f"""
        Analiza los siguientes comentarios de clientes:
        {text_to_summarize}
        
        1. Proporciona un resumen conciso del sentimiento general y los temas clave.
        2. Proporciona 3 sugerencias accionables para mejorar basadas en los comentarios negativos.
        
        Formatea la salida como:
        Resumen: [Tu resumen]
        Sugerencias: [Tus sugerencias]
        """

        try:
            response = self.client.chat.completions.create(
                model=LLM_MODEL_NAME,
                messages=[
                    {"role": "system", "content": "Eres un asistente útil analizando comentarios de clientes."},
                    {"role": "user", "content": prompt}
                ]
            )
            
            content = response.choices[0].message.content
            
            # Análisis simple (la robustez podría mejorarse)
            if "Sugerencias:" in content:
                summary_part, suggestions_part = content.split("Sugerencias:", 1)
                summary = summary_part.replace("Resumen:", "").strip()
                suggestions = suggestions_part.strip()
            else:
                summary = content
                suggestions = "No se pudieron analizar las sugerencias."
                
            return summary, suggestions

        except Exception as e:
            print(f"Error llamando al LLM: {e}")
            return "Error generando resumen.", "Error generando sugerencias."