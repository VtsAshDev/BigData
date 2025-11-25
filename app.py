import streamlit as st
import pandas as pd
import model
import view
import subprocess
import time

def main():
    """
    Controlador principal com botão para gerar dados e opção de upload.
    """
    st.set_page_config(
        page_title="Análise de Vendas | Dashboard",
        page_icon="📊",
        layout="wide"
    )

    st.sidebar.image("logo.png", use_column_width=True)
    st.sidebar.title("⚙️ Opções de Dados")

    df = None
    
    # --- Lógica de Carregamento de Dados ---
    try:
        df = model.load_dataset()
        st.sidebar.success("Dados carregados com sucesso!")
    except FileNotFoundError:
        st.sidebar.warning("Arquivo de dados padrão não encontrado.")
        st.sidebar.write("Escolha uma das opções abaixo:")

        # Botão para gerar dados dinamicamente
        if st.sidebar.button("🚀 Gerar Dados de Exemplo"):
            try:
                with st.spinner("Gerando o arquivo `vendas_simuladas.csv`..."):
                    # Executa o script em um subprocesso
                    subprocess.run(["python", "data_generator.py"], check=True, capture_output=True)
                
                st.sidebar.success("Dados gerados com sucesso!")
                time.sleep(2)  # Pausa para o usuário ler a mensagem
                st.rerun()     # Recarrega a aplicação para ler o novo arquivo
            except subprocess.CalledProcessError as e:
                st.error("Ocorreu um erro ao gerar os dados:")
                st.code(e.stderr.decode())
                st.stop()
            except FileNotFoundError:
                st.error("Erro: O comando 'python' não foi encontrado. Verifique se o Python está instalado e configurado no PATH do sistema.")
                st.stop()

        st.sidebar.markdown("---")
        
        # Opção de Upload como alternativa
        st.sidebar.info("Ou suba seu próprio arquivo:")
        uploaded_file = st.sidebar.file_uploader(
            "Escolha um arquivo CSV", 
            type="csv",
            label_visibility="collapsed"
        )
        
        if uploaded_file is not None:
            temp_df = pd.read_csv(uploaded_file)
            df = model.perform_feature_engineering(temp_df)
        else:
            st.info("Aguardando dados para iniciar a análise. Use as opções na barra lateral.")
            st.stop()

    if df is None:
        st.error("Não foi possível carregar ou processar os dados. Verifique o arquivo e tente novamente.")
        st.stop()

    # --- Filtros (só aparecem depois que os dados são carregados) ---
    st.sidebar.title("📊 Filtros do Dashboard")
    categorias = ['Todas'] + list(df['Categoria'].unique())
    categorias_selecionadas = st.sidebar.multiselect(
        "Selecione a Categoria do Produto", 
        categorias, 
        default=['Todas']
    )
    df_filtrado = model.filter_data(df, categorias_selecionadas)

    # --- Layout Principal do Dashboard ---
    st.title("📊 Dashboard de Análise de Vendas")
    st.markdown("Explore os dados de vendas do restaurante de forma interativa.")
    st.markdown("---")
    view.exibir_kpis(df_filtrado)
    st.markdown("---")
    st.subheader("📈 Análise de Vendas e Itens")
    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            view.grafico_temporal(df_filtrado)
    with col2:
        with st.container(border=True):
            view.grafico_top_itens(df_filtrado)
    st.markdown("---")
    st.subheader("🔥 Horários de Pico de Vendas")
    with st.container(border=True):
        view.grafico_calor_vendas(df_filtrado)
    st.markdown("---")
    with st.expander("🔍 Análises Adicionais", expanded=False):
        st.subheader("Preço vs. Quantidade")
        with st.container(border=True):
            view.grafico_scatter(df_filtrado)

if __name__ == "__main__":
    main()
