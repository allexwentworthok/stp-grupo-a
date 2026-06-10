import streamlit as st
import json
import pandas as pd
import plotly.express as px
from pathlib import Path

# Configuración básica de la página
st.set_page_config(page_title="STP Grupo A", page_icon="📈", layout="wide")

st.title("📊 STP — Grupo A · Taller de Datos UT2-1")

# Ruta al archivo JSON generado por tu script build_stp_grupo_a.py
json_path = Path("data/stp-grupo-a-data.json")

if not json_path.exists():
    st.error(f"No se encontró el archivo de datos en: {json_path}. Por favor, corre primero `python build_stp_grupo_a.py --json`")
    st.stop()

# Cargar los datos
with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)

st.markdown(f"**Período:** {data.get('periodo', '')} | **Generado:** {data.get('generated_at', '')}")
st.divider()

# Mostrar cada indicador como una tarjeta
for ind in data.get("indicators", []):
    st.subheader(ind.get("title", "Indicador"))
    st.write(ind.get("intro", ""))
    
    points = ind.get("points", [])
    if points:
        # Convertir a DataFrame para facilitar Plotly
        df = pd.DataFrame(points, columns=["Período", ind.get("y_label", "Valor")])
        
        chart_type = ind.get("chart_type", "line")
        if chart_type == "bar":
            fig = px.bar(df, x="Período", y=ind.get("y_label", "Valor"))
        else:
            fig = px.line(df, x="Período", y=ind.get("y_label", "Valor"), markers=True)
            
        fig.update_layout(margin=dict(l=0, r=0, t=30, b=0))
        st.plotly_chart(fig, use_container_width=True)
        
        st.info(f"**Conclusión:** {ind.get('conclusion', '')}")
    else:
        st.warning("No hay datos para este indicador.")
        
    st.divider()
