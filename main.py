import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
import matplotlib.dates as mdates

from setup import SRC, SRC_META, ABR_STYLE, SEARCH_WORD, contains_impossible, setup_df
from page_sections.welcome import *
from page_sections.questions import *
from page_sections.resolutions import *

df = pd.read_csv(SRC, sep='\t')

def main(df):

    welcome(df)
    questions()

    st.title("Resolución de las preguntas")
    show_difficulties(df_difficulties)
    st.divider()

    show_styles(df_style)
    st.divider()

    show_top_users(df_top_users)
    st.divider()

    show_months(df_month_creation)
    st.divider()

    show_impossible(df_impossible, df)
    st.divider()


if __name__ == "__main__":
    print(f"Archivo '{SRC}' Cargado Satisfactoriamente!")
    df = df.fillna("Sin Identificar")
    setup_df(df)

    df_difficulties = df.value_counts("difficulty")
    df_style = df.value_counts("gameStyle")
    df_top_users = df.value_counts("maker").head(10)
    df_month_creation = df.value_counts("month_upload")
    df_impossible = df[df["has_impossible"]]

    main(df)
