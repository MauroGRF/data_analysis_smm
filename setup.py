import pandas as pd

SRC = "data/smm-courses.csv"
SRC_META = "data/smm-course-meta.csv"

ABR_STYLE = {
    "mariobros": "SMB",
    "mariobros3": "SMB3",
    "marioworld": "SMW",
    "mariobrosu": "NSMBU"
}

SEARCH_WORD = ["imposible", "impossible", "impossible", "impossibile", "impossível", "fukanou", "kaizo", "99%"]


def contains_impossible(title):
    for word in SEARCH_WORD:
        if title.lower().find(word) != -1:
            return True
    return False


def setup_df(df):
    df["creation"] = pd.to_datetime(df["creation"], format='mixed')
    df["month_upload"] = df["creation"].dt.month
    df["has_impossible"] = df["title"].apply(contains_impossible)

    meses_espanol = {
        1: 'Enero', 2: 'Febrero', 3: 'Marzo', 4: 'Abril',
        5: 'Mayo', 6: 'Junio', 7: 'Julio', 8: 'Agosto',
        9: 'Septiembre', 10: 'Octubre', 11: 'Noviembre', 12: 'Diciembre'
    }
    df["month_name"] = df["month_upload"].map(meses_espanol)
    df["gameStyle"] = df["gameStyle"].apply(lambda x: ABR_STYLE[x.lower()])
