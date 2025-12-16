from src.database.db_manager import DbManager
from src.models.classifier import Classifier
from src.analysis.statistics import calculate_statistics, display_statistics
from src.models.llm_summarizer import LlmSummarizer
from src.config import DATABASE_PATH

def main():
    print("Iniciando Pipeline de Análisis de Sentimientos...")

    # Inicializar gestor de base de datos y conectar
    db_manager = DbManager(DATABASE_PATH)
    comments = db_manager.get_comments()
    
    if not comments:
        print("No se encontraron comentarios en la base de datos. Por favor ejecuta seed_db.py primero.")
        return

    print(f"Se cargaron {len(comments)} comentarios de la base de datos.")

    # Inicializar clasificador y clasificar comentarios
    print("Inicializando Clasificador...")
    classifier = Classifier()
    print("Clasificando comentarios...")
    classified_comments = classifier.classify_comments(comments)

    # Calcular estadísticas para comentarios clasificados
    statistics = calculate_statistics(classified_comments)

    # Inicializar resumidor LLM y generar resumen y sugerencias
    print("Inicializando Resumidor LLM...")
    llm_summarizer = LlmSummarizer()
    print("Generando resumen y sugerencias...")
    summary, suggestions = llm_summarizer.generate_summary_and_suggestions(classified_comments)

    # Imprimir estadísticas, resumen y sugerencias
    print("\n" + "="*30)
    print("RESULTADOS")
    print("="*30)
    display_statistics(statistics)
    print("\n--- Resumen ---")
    print(summary)
    print("\n--- Sugerencias de Mejora ---")
    print(suggestions)
    
    # Opcional: Actualizar base de datos con sentimientos (si es necesario)
    # for c in classified_comments:
    #     db_manager.update_comment_sentiment(c['id'], c['sentiment'])

    db_manager.close_connection()

if __name__ == "__main__":
    main()