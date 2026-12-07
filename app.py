from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

car_data = pd.read_csv(Path(__file__).resolve().with_name("vehicles.csv"))

st.header("Gráficos de Análise Exploratória de Dados (EDA)")

show_hist = st.checkbox("Exibir Histograma de Odometer") #Checkbox para exibir o histograma de odometer
if show_hist: #Exibindo o histograma de odometer
    st.write("Exibindo Histograma de Odometer")
    fig = px.histogram(car_data, x="odometer") 
    st.plotly_chart(fig)

show_scatter = st.checkbox("Exibir Gráfico de Dispersão de Odometer vs Price") #Checkbox para exibir o gráfico de dispersão de odometer vs price
if show_scatter: #Exibindo o gráfico de dispersão de odometer vs price
    st.write("Exibindo Gráfico de Dispersão de Odometer vs Price")
    fig = px.scatter(car_data, x="odometer", y="price") 
    st.plotly_chart(fig, use_container_width=True) #Container width para controlar o tamanho do gráfico e evitar que ele fique muito grande ou pequeno na tela. 
    
