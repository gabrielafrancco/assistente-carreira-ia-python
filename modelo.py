import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("dados.csv")

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df["habilidades"])

def recomendar_carreira(entrada_usuario):
    entrada_vec = vectorizer.transform([entrada_usuario])
    similaridade = cosine_similarity(entrada_vec, X)
    indice = similaridade.argmax()

    area = df.iloc[indice]["area"]
    habilidades = df.iloc[indice]["habilidades"]

    return area, habilidades