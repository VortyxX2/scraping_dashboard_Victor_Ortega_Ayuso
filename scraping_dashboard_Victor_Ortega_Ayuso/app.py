import streamlit as st
import pandas as pd

st.title('Dashboard de Libros')

df = pd.read_csv('libros.csv')

st.sidebar.header('Filtros')

ratings = sorted(df['Rating'].unique())
rating_sel = st.sidebar.multiselect(
    'Rating (Estrellas):',
    options=ratings,
    default=ratings
)

min_p = float(df['Precio_Libras'].min())
max_p = float(df['Precio_Libras'].max())

rango_p = st.sidebar.slider(
    'Rango de Precio (£):',
    min_value=min_p,
    max_value=max_p,
    value=(min_p, max_p)
)

df_filtrado = df[
    (df['Rating'].isin(rating_sel)) &
    (df['Precio_Libras'] >= rango_p[0]) &
    (df['Precio_Libras'] <= rango_p[1])
]

st.header('Resultados')
st.dataframe(df_filtrado)

st.header('Libros por Rating')
conteo = df_filtrado['Rating'].value_counts().sort_index()
st.bar_chart(conteo)