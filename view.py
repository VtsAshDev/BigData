import streamlit as st
import plotly.express as px
import pandas as pd

def exibir_kpis(df):
    """
    Exibe os KPIs (Key Performance Indicators) em colunas.
    """
    if df.empty:
        st.warning("Nenhum dado disponível para os filtros selecionados.")
        return

    total_vendas = df['Valor_Total'].sum()
    total_itens = df['Quantidade'].sum()
    preco_medio_item = total_vendas / total_itens if total_itens > 0 else 0
    
    st.subheader("Métricas Principais")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(label="💰 Receita Total", value=f"R$ {total_vendas:,.2f}")
    with col2:
        st.metric(label="📦 Itens Vendidos", value=f"{total_itens:,}")
    with col3:
        st.metric(label="🪙 Preço Médio por Item", value=f"R$ {preco_medio_item:,.2f}")

def grafico_temporal(df):
    """
    Exibe o gráfico de vendas ao longo do tempo.
    """
    if not df.empty:
        df_temporal = df.set_index('DataHora').resample('D')['Valor_Total'].sum().reset_index()
        fig = px.line(
            df_temporal, 
            x='DataHora', 
            y='Valor_Total', 
            title='Receita Diária',
            labels={'DataHora': 'Data', 'Valor_Total': 'Receita (R$)'}
        )
        fig.update_layout(
            title_font_size=20,
            title_x=0.5,
            xaxis_title=None,
            yaxis_title='Receita (R$)',
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Sem dados para exibir o gráfico de receita diária.")

def grafico_top_itens(df):
    """
    Exibe o gráfico de top 10 itens mais vendidos.
    """
    if not df.empty:
        top_itens = df.groupby('Item')['Quantidade'].sum().nlargest(10).sort_values(ascending=True)
        fig = px.bar(
            top_itens, 
            x=top_itens.values, 
            y=top_itens.index, 
            orientation='h',
            title='Top 10 Itens Mais Vendidos',
            labels={'x': 'Quantidade Vendida', 'y': 'Item'}
        )
        fig.update_layout(
            title_font_size=20,
            title_x=0.5,
            xaxis_title='Quantidade',
            yaxis_title=None,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Sem dados para exibir o gráfico de top itens.")

def grafico_scatter(df):
    """
    Exibe o gráfico de dispersão de Preço Unitário vs. Quantidade.
    """
    if not df.empty:
        fig = px.scatter(
            df, 
            x='Preco_Unitario', 
            y='Quantidade', 
            color='Categoria',
            title='Preço Unitário vs. Quantidade Vendida',
            labels={'Preco_Unitario': 'Preço Unitário (R$)', 'Quantidade': 'Quantidade Vendida'}
        )
        fig.update_layout(
            title_font_size=20,
            title_x=0.5,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Sem dados para exibir o gráfico de dispersão.")

def grafico_calor_vendas(df):
    """
    Exibe um gráfico de calor mostrando a receita por dia da semana e hora.
    """
    if not df.empty:
        # Agrupar por dia da semana e hora, somando o valor total
        heatmap_data = df.groupby(['dia_semana', 'hora'])['Valor_Total'].sum().reset_index()
        
        # Ordenar os dias da semana
        dias_ordem = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        heatmap_data['dia_semana'] = pd.Categorical(heatmap_data['dia_semana'], categories=dias_ordem, ordered=True)
        
        # Criar a tabela pivot
        heatmap_pivot = heatmap_data.pivot_table(index='dia_semana', columns='hora', values='Valor_Total', fill_value=0)
        
        fig = px.imshow(
            heatmap_pivot,
            labels=dict(x="Hora do Dia", y="Dia da Semana", color="Receita (R$"),
            x=heatmap_pivot.columns,
            y=heatmap_pivot.index,
            title="Mapa de Calor: Receita por Dia e Hora",
            color_continuous_scale=px.colors.sequential.Viridis
        )
        
        fig.update_layout(
            title_font_size=20,
            title_x=0.5,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Sem dados para exibir o mapa de calor.")
