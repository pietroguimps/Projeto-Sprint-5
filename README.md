https://projeto-sprint-5-77vz.onrender.com/
# Projeto Sprint 5 — Análise de anúncios de veículos

Aplicação de análise exploratória de dados (EDA) desenvolvida como projeto de estudo do Sprint 5 do bootcamp de Analista de Dados da TripleTen. O projeto usa dados de anúncios de veículos usados para visualizar a distribuição da quilometragem e sua relação com o preço.

## Funcionalidades

- Exibe um histograma da quilometragem (`odometer`) dos veículos.
- Compara quilometragem e preço (`price`) em um gráfico de dispersão.
- Permite escolher quais gráficos exibir por meio de controles na página.
- Inclui um notebook com uma exploração inicial dos dados.

## Tecnologias

- Python
- Pandas
- Streamlit
- Plotly Express
- Jupyter Notebook (para o notebook de análise)

## Estrutura do projeto

```text
Projeto-Sprint-5/
├── app.py
├── vehicles.csv
├── notebooks/
│   └── EDA.ipynb
├── requirements/
│   └── requirement.txt
└── streamlit/
    └── config.toml
```

## Dados

O arquivo `vehicles.csv` contém anúncios de veículos e atributos como preço, ano e modelo, condição, combustível, quilometragem, transmissão, tipo de veículo, cor e data de publicação. Os gráficos do aplicativo usam as colunas `odometer` e `price`.

## Como executar

É necessário ter Python instalado. No terminal, a partir da pasta do projeto, crie e ative um ambiente virtual e instale as dependências:

```bash
python -m venv .venv
```

Ative o ambiente virtual:

```bash
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

Instale as dependências e inicie o aplicativo:

```bash
python -m pip install -r requirements/requirement.txt
streamlit run app.py
```

O Streamlit exibirá no terminal o endereço local do aplicativo. Abra esse endereço no navegador.

### Executar o notebook (opcional)

Com o ambiente virtual ativado, instale o Jupyter Notebook, se ainda não estiver instalado, e abra o notebook a partir da pasta do projeto:

```bash
python -m pip install notebook
jupyter notebook notebooks/EDA.ipynb
```

## Objetivo de aprendizagem

Praticar a leitura e exploração de dados tabulares, a criação de visualizações com Plotly Express e a apresentação de resultados em uma aplicação interativa com Streamlit.
