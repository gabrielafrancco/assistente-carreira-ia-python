import streamlit as st
from modelo import recomendar_carreira

st.title("Assistente Inteligente de Carreira com IA")

st.write("Digite suas habilidades abaixo:")

entrada = st.text_input("Exemplo: Python, Excel, SQL")

if st.button("Analisar"):
    area, habilidades = recomendar_carreira(entrada)

    st.success(f"Área recomendada: {area}")
    st.write(f"Habilidades importantes: {habilidades}")