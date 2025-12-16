from transformers import pipeline
from src.config import MODEL_NAME

class Classifier:
    def __init__(self):
        self.model = self.load_model()

    def load_model(self):
        # Cargar un modelo pre-entrenado de análisis de sentimientos
        return pipeline("sentiment-analysis", model=MODEL_NAME)

    def predict(self, comment):
        # Predecir el sentimiento de un comentario dado (Positivo o Negativo)
        result = self.model(comment)[0]
        # Mapear etiqueta a "Positive" o "Negative"
        # distilbert-base-uncased-finetuned-sst-2-english devuelve 'POSITIVE' o 'NEGATIVE'
        label = result['label']
        if label == 'POSITIVE':
            return 'Positive'
        else:
            return 'Negative'

    def classify_comments(self, comments):
        # Predecir sentimientos para un lote de comentarios
        
        classified_comments = []
        for comment_data in comments:
            # comment_data es (id, comment_text, sentiment)
            
            comment_id = comment_data[0]
            comment_text = comment_data[1]
            
            sentiment = self.predict(comment_text)
            
            classified_comments.append({
                'id': comment_id,
                'comment': comment_text,
                'sentiment': sentiment
            })
            
        return classified_comments