import numpy as np
import pandas as pd
from configuracao import ANO_INICIAL, HORIZONTE_PREVISAO

class SeriesTemporais:
    def __init__(self):
        pass

    def projecao_arima_simplificada(self, historia, anos_futuros=10):
        """
        Implementa um modelo AutoRegressivo Integrado (ARIMA) simplificado para projeção.
        y_t = c + phi * y_{t-1} + theta * e_{t-1}
        """
        # Estimativa simples de tendência (Drift)
        n = len(historia)
        if n < 2: return np.array([historia[-1]] * anos_futuros)
        
        # Regressão linear simples para capturar tendência
        x = np.arange(n)
        coef = np.polyfit(x, historia, 1)
        tendencia = coef[0]
        intercepto = coef[1]
        
        previsoes = []
        ultimo_valor = historia[-1]
        
        # Modelo Random Walk with Drift
        for t in range(1, anos_futuros + 1):
            # Adiciona componente estocástica
            ruido = np.random.normal(0, np.std(historia) * 0.1)
            valor_futuro = ultimo_valor + tendencia + ruido
            previsoes.append(valor_futuro)
            ultimo_valor = valor_futuro
            
        return np.array(previsoes)
        
    def prever_producao_futura(self, df):
        """
        Gera previsões para cada estado.
        Como só temos dados 'snapshots' (ano atual), vamos simular um histórico
        recente baseado em taxas de crescimento típicas (3-5% ao ano) para 'treinar' o modelo.
        """
        anos_futuros = [ANO_INICIAL + i for i in range(1, HORIZONTE_PREVISAO + 1)]
        
        # Criar DataFrame para resultados futuros
        resultados_futuros = []

        for idx, row in df.iterrows():
            producao_atual = row['Producao_Total_Ton']
            
            # Criar histórico sintético reverso (backcast)
            hist = []
            taxa_cresc = np.random.uniform(0.02, 0.05)
            for i in range(5, 0, -1):
                hist.append(producao_atual / ((1 + taxa_cresc) ** i))
            hist.append(producao_atual)
            
            projecao = self.projecao_arima_simplificada(hist, HORIZONTE_PREVISAO)
            
            # Adicionar a projeção de expansão calculada anteriormente como 'boost'
            if 'Ganho_Producao_Ton' in row:
                # O ganho de expansão é diluído ao longo dos anos
                ganho_anual = row['Ganho_Producao_Ton'] / HORIZONTE_PREVISAO
                projecao += np.cumsum([ganho_anual] * HORIZONTE_PREVISAO)

            for ano, valor in zip(anos_futuros, projecao):
                resultados_futuros.append({
                    'UF': row['UF'],
                    'Ano': ano,
                    'Producao_Previsao_Ton': valor
                })
                
        return pd.DataFrame(resultados_futuros)
