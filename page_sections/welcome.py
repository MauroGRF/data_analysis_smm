import pandas as pd
import matplotlib.pyplot as plt  
import streamlit as st

def welcome(df):
    st.title("Super Mario Maker \n Datos de niveles",text_alignment="center")
    st.image("src/images/SMM.png", width="stretch" ,caption="Super Mario Maker Logo")
    st.text("""Hola chicos, soy Mauro. Este dataframe es sobre información de niveles de Super Mario Maker, de WIIU/3DS""")

    st.divider()

    st.title("DataFrame Inspeccionado", text_alignment="center")
    st.dataframe(df)
    st.markdown(f"este Dataframe contiene un total de **{len(df)}** niveles registrados")
    st.text("Créditos: Leonardo Moraes - Kaggle")
    st.link_button("Fuente",url="https://www.kaggle.com/datasets/leomauro/smmnet?resource=download")

    st.divider()