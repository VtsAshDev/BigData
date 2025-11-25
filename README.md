# Dashboard de Análise de Vendas

Este é um dashboard interativo construído com Streamlit para analisar dados de vendas de um restaurante. A aplicação permite visualizar métricas chave, explorar tendências de vendas ao longo do tempo e identificar os produtos e horários de maior movimento.

## Pré-requisitos

Para garantir a compatibilidade e evitar problemas com as dependências, este projeto foi desenvolvido e testado com:

- **Python 3.11**

É altamente recomendável usar esta versão do Python para rodar o projeto.

## Configuração do Ambiente

Siga os passos abaixo para configurar o ambiente de desenvolvimento e rodar a aplicação localmente.

### 1. Crie e Ative um Ambiente Virtual (`venv`)

O uso de um ambiente virtual é uma boa prática para isolar as dependências do projeto e evitar conflitos com outros projetos Python em sua máquina.

**No Windows:**

```sh
# Cria o ambiente virtual na pasta 'venv'
python -m venv venv

# Ativa o ambiente
.\\venv\\Scripts\\activate
```

**No macOS ou Linux:**

```sh
# Cria o ambiente virtual na pasta 'venv'
python3 -m venv venv

# Ativa o ambiente
source venv/bin/activate
```

Após a ativação, você verá `(venv)` no início do seu prompt de comando, indicando que o ambiente está ativo.

### 2. Instale as Dependências

Com o ambiente virtual ativado, instale todas as bibliotecas necessárias usando o arquivo `requirements.txt`.

```sh
pip install -r requirements.txt
```

## Como Rodar a Aplicação

Existem duas maneiras de obter os dados necessários para a aplicação:

### Opção A: Gerar os Dados Manualmente (Recomendado)

Antes de iniciar o dashboard, você pode gerar o arquivo de dados `vendas_simuladas.csv` executando o seguinte script no seu terminal:

```sh
python data_generator.py
```

Isso criará o arquivo necessário no diretório `data/raw/`.

### Opção B: Gerar os Dados pela Interface

Se o arquivo de dados não for encontrado ao iniciar a aplicação, a barra lateral do dashboard exibirá um botão **"🚀 Gerar Dados de Exemplo"**. Clicar neste botão executará o `data_generator.py` e, em seguida, recarregará a página com os dados prontos para análise.

### Iniciando o Dashboard

Após garantir que os dados estão disponíveis (usando a Opção A ou B), inicie o servidor do Streamlit com o comando:

```sh
streamlit run app.py
```

A aplicação será aberta automaticamente em uma nova aba do seu navegador.

## (Opcional) Criando um Executável

Para distribuir esta aplicação como um arquivo `.exe` para Windows, você pode usar o PyInstaller.

1.  **Instale o PyInstaller:**
    ```sh
    pip install pyinstaller
    ```

2.  **Execute o comando de build:**
    Navegue até a raiz do projeto no terminal e execute:
    ```sh
    pyinstaller --name "DashboardVendas" --onefile --windowed --add-data "data;data" --add-data ".streamlit;.streamlit" app.py
    ```

3.  **Encontre o executável:**
    O arquivo `DashboardVendas.exe` estará disponível na pasta `dist` que será criada no diretório do projeto.
