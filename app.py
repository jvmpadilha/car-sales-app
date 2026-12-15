import pandas as pd
import plotly.express as px
import streamlit as st

@st.cache_data
def load_data():
    return pd.read_csv('vehicles.csv')

car_data = load_data()

# Cabeçalho principal
st.title('Anúncios de Venda de Carros nos EUA')

# Introdução
st.write("""
Este aplicativo permite explorar um conjunto de dados com mais de 50.000 anúncios 
de venda de carros usados nos Estados Unidos. Use os botões abaixo para visualizar 
gráficos interativos sobre os dados.
""")

st.divider()

# Seção do histograma
st.header('Distribuição da Quilometragem')
st.write("""
O gráfico abaixo mostra quantos carros existem em cada faixa de quilometragem. 
Quanto mais alta a barra, mais carros anunciados com aquela quilometragem.
""")

hist_button = st.checkbox('Criar histograma')
if hist_button:
    fig = px.histogram(car_data, x='odometer',
                       labels={'odometer': 'Quilometragem', 'count': 'Quantidade de carros'},
                       title='Distribuição da Quilometragem dos Carros')
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# Seção do gráfico de dispersão
st.header('Relação entre Quilometragem e Preço')
st.write("""
O gráfico abaixo mostra a relação entre a quilometragem e o preço de cada carro. 
Cada ponto representa um anúncio. É possível observar que carros com maior 
quilometragem tendem a ter preços mais baixos.
""")

scatter_button = st.checkbox('Criar gráfico de dispersão')
if scatter_button:
    fig = px.scatter(car_data, x='odometer', y='price',
                     labels={'odometer': 'Quilometragem', 'price': 'Preço (USD)'},
                     title='Quilometragem vs Preço')
    st.plotly_chart(fig, use_container_width=True)
