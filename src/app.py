import streamlit as st
import pandas as pd
import sys
import os

# Agregar el directorio raíz al path para permitir importaciones absolutas
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.database.db_manager import DbManager
from src.models.classifier import Classifier
from src.models.llm_summarizer import LlmSummarizer
from src.analysis.statistics import calculate_statistics
from src.config import DATABASE_PATH

# Configuración de la página
st.set_page_config(
    page_title="Análisis de Sentimientos con LLM",
    page_icon="🤖",
    layout="wide"
)

st.title("📊 Dashboard de Análisis de Sentimientos")
st.markdown("""
Esta aplicación analiza comentarios de clientes utilizando **Inteligencia Artificial**.
1. **Clasifica** cada comentario como Positivo o Negativo.
2. **Genera estadísticas** de satisfacción.
3. **Crea un resumen ejecutivo** y sugerencias usando un LLM.
""")

# --- Carga de Datos ---
def load_data():
    if not os.path.exists(DATABASE_PATH):
        return None
    db = DbManager(DATABASE_PATH)
    comments = db.get_comments()
    db.close_connection()
    return comments

comments_data = load_data()

if not comments_data:
    st.warning("⚠️ No se encontraron datos. Por favor ejecuta `python seed_db.py` en la terminal primero.")
    st.stop()

# Mostrar datos crudos
with st.expander("Ver Datos Crudos (Base de Datos)", expanded=False):
    df_raw = pd.DataFrame(comments_data, columns=['ID', 'Comentario', 'Sentimiento_Guardado'])
    st.dataframe(df_raw, use_container_width=True)

# --- Carga de Modelos (Cacheada) ---
@st.cache_resource
def get_classifier():
    return Classifier()

@st.cache_resource
def get_llm_summarizer():
    return LlmSummarizer()

# --- Botón de Acción ---
if st.button("🚀 Ejecutar Análisis Completo", type="primary"):
    
    with st.spinner('Cargando modelos y analizando comentarios... esto puede tardar unos segundos.'):
        # 1. Clasificación
        classifier = get_classifier()
        classified_data = classifier.classify_comments(comments_data)
        
        # Crear DF con resultados
        results_df = pd.DataFrame(classified_data)
        
        # 2. Estadísticas
        stats = calculate_statistics(classified_data)
        
        # 3. Resumen LLM
        llm = get_llm_summarizer()
        summary, suggestions = llm.generate_summary_and_suggestions(classified_data)
        
        st.success("¡Análisis completado exitosamente!")
        
        # --- Visualización de Resultados ---
        
        # 1. Métricas Clave
        st.markdown("### 📈 Métricas Clave")
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Comentarios", stats['total_comments'])
        col2.metric("Positivos", f"{stats['positive_count']}", delta=f"{stats['positive_percentage']:.1f}%")
        col3.metric("Negativos", f"{stats['negative_count']}", delta=f"-{stats['negative_percentage']:.1f}%", delta_color="inverse")
        
        st.divider()

        # 2. Gráficos y Tablas
        col_chart, col_table = st.columns([1, 2])
        
        with col_chart:
            st.markdown("### Distribución")
            # Reestructurar datos para que cada sentimiento sea una columna y así poder asignar colores
            chart_data = pd.DataFrame({
                'Positivo': [stats['positive_count']],
                'Negativo': [stats['negative_count']]
            })
            st.bar_chart(chart_data, color=["#28a745", "#dc3545"])
            
        with col_table:
            st.markdown("### Detalle Clasificado")
            # Colorear filas según sentimiento
            def color_sentiment(val):
                color = '#d4edda' if val == 'Positive' else '#f8d7da' # Verde claro / Rojo claro
                return f'background-color: {color}; color: black'
            
            st.dataframe(
                results_df[['comment', 'sentiment']].style.applymap(color_sentiment, subset=['sentiment']),
                use_container_width=True,
                height=300
            )

        st.divider()

        # 3. Insights de IA
        st.markdown("### 🧠 Insights de Inteligencia Artificial")
        col_sum, col_sug = st.columns(2)
        
        with col_sum:
            st.info(f"**Resumen Ejecutivo**\n\n{summary}")
            
        with col_sug:
            st.warning(f"**Sugerencias de Mejora**\n\n{suggestions}")
