import numpy as np
from configuracao import NUM_SIMULACOES_MONTE_CARLO

class AnaliseRisco:
    def __init__(self):
        self.n_simulacoes = NUM_SIMULACOES_MONTE_CARLO

    def executar_monte_carlo(self, df):
        """
        Simulação de Monte Carlo para estimar a probabilidade de quebra de safra (prejuízo).
        """
        probabilidades_quebra = []
        valor_em_risco_var = [] # Value at Risk (VaR)
        
        for idx, row in df.iterrows():
            # Parâmetros da distribuição da produção
            media_prod = row['Producao_Total_Ton']
            std_prod = media_prod * 0.15 # Assumindo 15% de variabilidade natural
            
            # Simular N safras
            simulacoes = np.random.normal(media_prod, std_prod, self.n_simulacoes)
            
            # Calcular lucro para cada simulação
            # Receita = Simulação * Preço (com flutuação de preço tbm)
            preco_simulado = np.random.normal(60, 5, self.n_simulacoes)
            receitas = simulacoes * preco_simulado
            custo_fixo = row['Custo_Total_BRL']
            
            lucros = receitas - custo_fixo
            
            # Probabilidade de Lucro < 0
            n_prejuizos = np.sum(lucros < 0)
            prob_quebra = (n_prejuizos / self.n_simulacoes) * 100
            
            # VaR (5% pior cenário)
            var_5 = np.percentile(lucros, 5)
            
            probabilidades_quebra.append(prob_quebra)
            valor_em_risco_var.append(var_5)
            
        df['Risco_Quebra_Safra_Pct'] = probabilidades_quebra
        df['VaR_5_Percent_BRL'] = valor_em_risco_var
        
        return df
