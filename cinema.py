import streamlit as st
import pandas as pd
st.set_page_config(
    page_title= "Absolute",
    page_icon= "👌"
)
st.title("Cinema Absoluto")
upload_file = st.file_uploader("Insira o arquivo csv", type="csv")
if upload_file:
    df = pd.read_csv(upload_file)
    
    st.subheader("Dados Originais")
    st.dataframe(df)
   

    st.subheader("Estátiscas") 
    st.write(df.describe())

    st.bar_chart(df.set_index('Titulo')['Avaliação'])