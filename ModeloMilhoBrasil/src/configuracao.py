import os

# Configurações Globais
SEMENTE_ALEATORIA = 42
DIRETORIO_BASE = os.path.dirname(os.path.abspath(__file__))
DIRETORIO_DADOS = os.path.join(DIRETORIO_BASE, '..', 'dados')
DIRETORIO_RESULTADOS = os.path.join(DIRETORIO_BASE, '..', 'resultados')

# Parâmetros de Simulação
ANO_INICIAL = 2024
HORIZONTE_PREVISAO = 10  # anos
NUM_SIMULACOES_MONTE_CARLO = 1000

# Parâmetros Econômicos
PRECO_TONELADA_MILHO_BRL = 60.00  # Preço base por saca ou unidade ajustada
CUSTO_POR_HECTARE_BRL = 3500.00

# Estados do Brasil (Siglas)
ESTADOS = [
    'AC', 'AL', 'AP', 'AM', 'BA', 'CE', 'DF', 'ES', 'GO', 'MA',
    'MT', 'MS', 'MG', 'PA', 'PB', 'PR', 'PE', 'PI', 'RJ', 'RN',
    'RS', 'RO', 'RR', 'SC', 'SP', 'SE', 'TO'
]

# Configuração de Plots
COR_MAPA_BASE = '#f0f0f0'
COR_PRODUCAO_BAIXA = '#ffffcc'
COR_PRODUCAO_ALTA = '#800026'
TAMANHO_FIGURA_MAPA = (12, 10)
