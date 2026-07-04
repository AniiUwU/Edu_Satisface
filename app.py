import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración de la página
st.set_page_config(page_title="EduSatisface BI", layout="wide")
st.title("📊 EduSatisface BI - Plataforma Analítica")
st.write("Análisis interactivo de evaluaciones y satisfacción estudiantil.")

# Cargar los datos
@st.cache_data
def load_data():
    # Lee directamente tu archivo CSV de 5000 registros
    df = pd.read_csv('evaluaciones_5k_adicionales (2).csv')
    return df

try:
    df = load_data()
    
    # --- SECCIÓN 1: KPIs Principales ---
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total de Evaluaciones", f"{len(df):,}")
    c2.metric("NPS Promedio", round(df['nps'].mean(), 2))
    c3.metric("Estrellas Promedio", round(df['estrellas'].mean(), 2))
    c4.metric("CSI Promedio", round(df['csi'].mean(), 2))
    
    st.markdown("---")
    
    # --- SECCIÓN 2: Gráficos ---
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Distribución de Sentimientos")
        # Gráfico de torta analizando los comentarios
        fig1 = px.pie(df, names='sentimiento', color='sentimiento', 
                      color_discrete_map={'positivo':'#2ecc71', 'negativo':'#e74c3c', 'neutral':'#95a5a6'})
        st.plotly_chart(fig1, use_container_width=True)
        
    with col2:
        st.subheader("NPS Promedio por Facultad")
        # Gráfico de barras de facultades
        df_fac = df.groupby('facultad')['nps'].mean().reset_index().sort_values('nps', ascending=False)
        fig2 = px.bar(df_fac, x='facultad', y='nps', text_auto='.2f', color='facultad')
        st.plotly_chart(fig2, use_container_width=True)
        
    st.subheader("Top 10 Cursos con Mejor CSI (Customer Satisfaction Index)")
    df_curso = df.groupby('curso')['csi'].mean().reset_index().sort_values('csi', ascending=False).head(10)
    fig3 = px.bar(df_curso, x='csi', y='curso', orientation='h', color='csi', color_continuous_scale='Viridis')
    st.plotly_chart(fig3, use_container_width=True)

except Exception as e:
    st.error(f"Error al cargar los datos. Asegúrate de que el archivo CSV se llame exactamente igual. Error: {e}")
