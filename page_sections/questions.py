import pandas as pd
import matplotlib.pyplot as plt  
import streamlit as st


def questions():

    st.title("Preparativos", text_alignment="center")
    st.subheader("Preguntas a desarrollar")
    st.markdown("""
    - ¿Cuantas dificultades existen en el juego? y de ellas, ¿Cuántos niveles hay por cada una?
    - ¿Cuántos niveles hay por estilo?
    - ¿Quienes son los usuarios que han subido más niveles?
    - ¿En qué meses suben más niveles?
    - ¿Cuántos niveles llevan la palabra 'Imposible'?
    
    """)

    st.divider()