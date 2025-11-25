import pandas as pd
import streamlit as st

def perform_feature_engineering(df):
    """
    Aplica a engenharia de features necessária no dataframe de vendas.
    Converte 'DataHora' e extrai 'hora' e 'dia_semana'.
    """
    try:
        df['DataHora'] = pd.to_datetime(df['DataHora'])
        df['hora'] = df['DataHora'].dt.hour
        df['dia_semana'] = df['DataHora'].dt.day_name()
        return df
    except Exception as e:
        st.error(f"Erro ao processar as colunas do arquivo: {e}")
        st.warning("Verifique se o arquivo CSV contém uma coluna 'DataHora' no formato correto.")
        return None

@st.cache_data
def load_dataset():
    """
    Carrega o dataset de vendas simuladas a partir do caminho padrão
    e aplica a engenharia de features.
    """
    try:
        df = pd.read_csv('data/raw/vendas_simuladas_bakcup.csv')
        return perform_feature_engineering(df)
    except FileNotFoundError:
        # Re-levanta a exceção para ser tratada no app.py
        raise FileNotFoundError("Arquivo 'vendas_simuladas_bakcup.csv' não encontrado.")

def filter_data(df, categorias):
    """
    Filtra o dataframe com base nas categorias selecionadas.
    """
    if 'Todas' in categorias or not categorias:
        return df
    return df[df['Categoria'].isin(categorias)]
