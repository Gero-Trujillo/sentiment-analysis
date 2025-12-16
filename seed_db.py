import os
from src.database.db_manager import DbManager
from src.config import DATABASE_PATH

def seed_database():
    print(f"Sembrando base de datos en {DATABASE_PATH}...")
    
    # Asegurar que el directorio de datos exista
    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)
    
    db = DbManager(DATABASE_PATH)
    db.create_comments_table()
    
    comments = [
        "¡Me encanta este producto! Funciona perfectamente.",
        "Experiencia terrible. El equipo de soporte fue grosero.",
        "Está bien, pero podría ser mejor.",
        "Calidad increíble para el precio.",
        "No es lo que esperaba. Muy decepcionado.",
        "Gran servicio, entrega rápida.",
        "La aplicación se cierra todo el tiempo. ¡Arréglalo!",
        "Estoy muy feliz con mi compra.",
        "El peor dinero que he gastado.",
        "Sentimiento neutral sobre esto."
    ]
    
    for comment in comments:
        db.insert_comment(comment)
        
    print(f"Se insertaron {len(comments)} comentarios.")
    db.close_connection()

if __name__ == "__main__":
    seed_database()