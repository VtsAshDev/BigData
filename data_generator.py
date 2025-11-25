import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# --- 1. CONFIGURAÇÃO DO DATASET ---
start_date = datetime(2025, 7, 1)
end_date = datetime(2025, 11, 30)
num_records = 10000

HORA_INICIO = 10
HORA_FIM = 18

# Menu e Preços (sem alterações)
menu = {
    'Cervejas': ['Brahma', 'Antarctica', 'Skol', 'Bohemia', 'Heineken 600ml', 'Budweiser Lata'],
    'Bebidas_Nao_Alcoolicas': ['Refrigerante Lata 350ml', 'Refrigerante 600ml Guaraná', 'Refrigerante 2lt Coca-Cola', 'Suco de Laranja', 'Água s/ Gás', 'Limonada Suíça', 'Outros (Lata/Cop)', 'H2O'],
    'Petiscos': ['Bolinho de Bacalhau (10 un)', 'Batata Frita', 'Filé de Frango Aperitivo', 'Peixe Frito (Porção)', 'Torresmo (porção)', 'Salsichão', 'Kibe (Porção)'],
    'Pratos_Principais': ['Bacalhau à moda da casa', 'Picanha', 'Churrasco Simples', 'Contra Filé Simples', 'Contra Filé à Osvaldo Aranha', 'Filé de Frango à Milanesa', 'Bife à Milanesa', 'Feijoada Completa (Sexta/Sábado)'],
    'Lanches': ['Café', 'Misto Quente', 'Pão c/ Ovo', 'Pão c/ Manteiga na Chapa', 'Sanduíche Queijo Prato'],
    'Guarnicoes_e_Saladas': ['Arroz', 'Arroz com Brócolis', 'Feijão', 'Farofa', 'Salada de Palmito (Grande)', 'Salada de Maionese'],
    'Drinks_e_Destilados': ['Caipirinha', 'Cuba Libre', 'Martini', 'Vodka Ice', 'Velho Barreiro', 'Ballantine’s', 'Whisky Red Label'],
    'Sobremesas': ['Pudim', 'Torta', 'Romeu e Julieta']
}
precos = {
    'Brahma': 11.00, 'Antarctica': 11.00, 'Skol': 11.00, 'Bohemia': 15.00, 'Heineken 600ml': 18.00, 'Budweiser Lata': 7.00,
    'Refrigerante Lata 350ml': 6.00, 'Refrigerante 600ml Guaraná': 9.00, 'Refrigerante 2lt Coca-Cola': 18.00, 'Suco de Laranja': 10.00, 'Água s/ Gás': 3.00, 'Limonada Suíça': 30.00, 'Outros (Lata/Cop)': 7.00, 'H2O': 7.00,
    'Bolinho de Bacalhau (10 un)': 35.00, 'Batata Frita': 15.00, 'Filé de Frango Aperitivo': 39.90, 'Peixe Frito (Porção)': 28.00, 'Torresmo (porção)': 14.90, 'Salsichão': 20.00, 'Kibe (Porção)': 20.00,
    'Bacalhau à moda da casa': 60.00, 'Picanha': 50.00, 'Churrasco Simples': 30.00, 'Contra Filé Simples': 33.00, 'Contra Filé à Osvaldo Aranha': 33.00, 'Filé de Frango à Milanesa': 26.00, 'Bife à Milanesa': 26.00, 'Feijoada Completa (Sexta/Sábado)': 25.00,
    'Café': 3.00, 'Misto Quente': 9.00, 'Pão c/ Ovo': 6.50, 'Pão c/ Manteiga na Chapa': 6.00, 'Sanduíche Queijo Prato': 12.00,
    'Arroz': 4.00, 'Arroz com Brócolis': 8.00, 'Feijão': 2.50, 'Farofa': 4.00, 'Salada de Palmito (Grande)': 25.00, 'Salada de Maionese': 8.00,
    'Caipirinha': 12.00, 'Cuba Libre': 13.00, 'Martini': 14.00, 'Vodka Ice': 5.00, 'Velho Barreiro': 4.00, 'Ballantine’s': 10.00, 'Whisky Red Label': 90.00,
    'Pudim': 5.00, 'Torta': 5.00, 'Romeu e Julieta': 6.00
}

# --- 2. GERAÇÃO DE DADOS SIMPLIFICADA E EFICIENTE ---

# --- Geração de Datas e Horas com Distribuição ---

# 1. Criar uma lista de todos os dias no período
total_days = (end_date - start_date).days
all_dates = [start_date + timedelta(days=i) for i in range(total_days)]

# 2. Definir pesos para os dias da semana (0=Seg, 6=Dom)
dias_semana_pesos = [0.17, 0.17, 0.17, 0.17, 0.17, 0.08, 0.07] # Soma ~ 1.0

# 3. Atribuir um peso a cada data na lista 'all_dates'
date_weights = [dias_semana_pesos[date.weekday()] for date in all_dates]
normalized_date_weights = np.array(date_weights) / sum(date_weights)

# 4. Escolher as datas base para cada transação com base nos pesos
base_dates = np.random.choice(all_dates, size=num_records, p=normalized_date_weights)

# 5. Definir pesos para as horas (pico de almoço)
horas = np.arange(HORA_INICIO, HORA_FIM)
pesos_horas = [0.10, 0.10, 0.20, 0.20, 0.10, 0.10, 0.10, 0.10] # Soma = 1.0

# 6. Escolher as horas para cada transação
chosen_hours = np.random.choice(horas, size=num_records, p=pesos_horas)

# 7. Gerar minutos e segundos aleatórios
random_minutes = np.random.randint(0, 60, num_records)
random_seconds = np.random.randint(0, 60, num_records)

# 8. Combinar tudo para criar o timestamp final de cada transação
time_deltas = [timedelta(hours=int(h), minutes=int(m), seconds=int(s)) for h, m, s in zip(chosen_hours, random_minutes, random_seconds)]
final_datetimes = [d + t for d, t in zip(base_dates, time_deltas)]


# --- Geração de Itens e Categorias (vetorizado) ---

# 1. Definir pesos para as categorias
categorias_nomes = list(menu.keys())
categorias_pesos = [0.10, 0.25, 0.10, 0.20, 0.05, 0.05, 0.15, 0.10] # Soma = 1.0

# 2. Escolher as categorias para cada transação
chosen_categories = np.random.choice(categorias_nomes, size=num_records, p=categorias_pesos)

# 3. Escolher um item aleatório de sua respectiva categoria para cada transação
chosen_items = [np.random.choice(menu[cat]) for cat in chosen_categories]

# 4. Gerar quantidades
quantidades = np.random.randint(1, 4, size=num_records)

# 5. Obter preços unitários
precos_unitarios = [precos[item] for item in chosen_items]


# --- 3. MONTAGEM DO DATAFRAME ---

df = pd.DataFrame({
    'ID_Transacao': [f'T{i+1:05}' for i in range(num_records)],
    'DataHora': final_datetimes,
    'Item': chosen_items,
    'Categoria': chosen_categories,
    'Preco_Unitario': precos_unitarios,
    'Quantidade': quantidades
})

# Calcular Valor_Total
df['Valor_Total'] = df['Preco_Unitario'] * df['Quantidade']


# --- 4. SALVAR DATASET ---
output_dir = 'data/raw'
output_path = os.path.join(output_dir, 'vendas_simuladas.csv')

# Garantir que o diretório de saída exista
os.makedirs(output_dir, exist_ok=True)

df.to_csv(output_path, index=False)

print(f"Dataset de {len(df)} transações gerado com sucesso!")
print(f"Salvo em: {output_path}")
