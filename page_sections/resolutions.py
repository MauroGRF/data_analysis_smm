import matplotlib.pyplot as plt
import streamlit as st

MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]


def show_difficulties(df_difficulties):
    st.subheader("¿Cuántas dificultades existen en el juego? ¿Y de ellas, cuántos niveles hay por cada una de ellas?")
    st.text("Se utilizó el siguiente código para dar con esa respuesta")
    st.code("""#Python
df_difficulties = df.value_counts("difficulty")
st.dataframe(df_difficulties)
df_difficulties.plot(kind="barh", x="difficulty", y="count", ax=ax, color="skyblue", legend=False, grid=True)""")
    st.text("En base al DataFrame a inspeccionar, se puede determinar los siguientes datos")
    fig_dif, ax_dif = plt.subplots()
    df_difficulties.plot(kind="barh", x="difficulty", y="count", ax=ax_dif, legend=False, grid=True)
    st.pyplot(fig_dif)
    st.dataframe(df_difficulties)


def show_styles(df_style):
    st.subheader("¿Cuántos niveles hay por estilo?")
    st.text("Se utilizó el siguiente código para dar con esa respuesta")
    st.code("""#Python
df_style = df.value_counts("gameStyle")
df_style.plot(kind="pie", ax=ax_style, color="green", grid=True)""")
    st.text("En base al DataFrame a inspeccionar, se puede determinar los siguientes datos")
    fig_style, ax_style = plt.subplots()
    df_style.plot(kind="pie", ax=ax_style, color="green", grid=True)
    st.pyplot(fig_style)
    st.dataframe(df_style)


def show_top_users(df_top_users):
    st.subheader("¿Quienes son los usuarios que han subido más niveles?")
    st.text("Se utilizó el siguiente código para dar con esa respuesta")
    st.code("""#Python
df_top_users = df.value_counts("maker").head(10)
st.dataframe(df_top_users)
df_top_users.plot(kind="barh", ax=ax_users, color="coral", legend=False, grid=True)""")
    st.text("En base al DataFrame a inspeccionar, se puede determinar los siguientes datos")
    fig_users, ax_users = plt.subplots()
    df_top_users.plot(kind="barh", ax=ax_users, color="coral", legend=False, grid=True)
    st.pyplot(fig_users)
    st.dataframe(df_top_users)


def show_months(df_month_creation):
    st.subheader("¿En qué meses suben más niveles?")
    st.text("Se utilizó el siguiente código para dar con esa respuesta")
    st.code("""#Python
df_month_creation = df.value_counts("month_upload")
st.dataframe(df_month_creation)
df_month_creation.sort_index().plot(kind="line", ax=ax_months, color="limegreen", legend=False, grid=True)""")
    st.text("En base al DataFrame a inspeccionar, se puede determinar los siguientes datos")
    fig_months, ax_months = plt.subplots()
    df_month_creation.sort_index().plot(kind="line", ax=ax_months, color="limegreen", legend=False, grid=True)
    ax_months.set_xticklabels(MESES, rotation=45, ha="right")
    st.pyplot(fig_months)
    st.dataframe(df_month_creation)


def show_impossible(df_impossible, df):
    st.subheader("¿Cuántos niveles hay que sean nombrados Imposibles?")
    st.text("Se utilizó el siguiente código para dar con esa respuesta")
    st.code("""#Python

SEARCH_WORD = ["imposible", "impossible", "impossible", "impossibile", "impossível" , "fukanou", "kaizo", "99%"]

def contains_impossible(title):
    for word in SEARCH_WORD:
        if title.lower().find(word) != -1:
            return True
    return False

df["has_impossible"] = df["title"].apply(contains_impossible)
df_impossible = df[df["has_impossible"]]
st.dataframe(df_impossible[["title", "maker", "difficulty"]])""")

    st.text("En base al DataFrame a inspeccionar, se puede determinar los siguientes datos")
    st.metric("Total de niveles con 'Imposible'", len(df_impossible))
    st.dataframe(df_impossible[["title", "maker", "difficulty"]])
    fig_imp, ax_imp = plt.subplots()
    df_impossible["gameStyle"].value_counts().plot(kind="pie", ax=ax_imp, color="tomato", legend=False, grid=True)
    ax_imp.set_title("Estilo de los niveles 'Imposible'")
    st.pyplot(fig_imp)

    st.markdown(f"Eso corresponde al {round(len(df_impossible)/len(df) * 100,2)}% de niveles")
