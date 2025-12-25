import pandas as pd
import numpy as np
from configuracao import ESTADOS, SEMENTE_ALEATORIA

np.random.seed(SEMENTE_ALEATORIA)

class GeradorDados:
    def __init__(self):
        self.estados = ESTADOS

    def gerar_dataset_base(self):
        """Gera um dataset sintético realista da produção de milho por estado."""
        dados = []
        
        # Fatores baseados na realidade (Centro-Oeste e Sul como maiores produtores)
        fatores_producao = {
            'MT': 10.0, 'PR': 8.0, 'GO': 7.5, 'MS': 7.0, 'MG': 5.0,
            'RS': 5.5, 'SP': 4.0, 'BA': 3.0, 'MA': 2.5, 'TO': 2.0,
            'PI': 1.5, 'SC': 3.0
        }

        for uf in self.estados:
            fator = fatores_producao.get(uf, 0.5)  # Fator padrão para outros estados
            
            # Variáveis
            area_plantada = np.random.normal(100000 * fator, 10000)  # Hectares
            if area_plantada < 0: area_plantada = 1000
            
            produtividade = np.random.normal(5.5 + (fator/5), 0.5)  # Toneladas/ha
            
            producao_total = area_plantada * produtividade
            
            chuva_mm = np.random.normal(1500 + (fator * 50), 300)
            
            teor_argila = np.clip(np.random.normal(30 + fator, 10), 10, 80) # %
            
            tecnologia_nivel = np.clip(np.random.normal(5 + (fator/2), 1), 1, 10) # 1 a 10
            
            area_degradada_recuperavel = area_plantada * np.random.uniform(0.2, 1.5) # Potencial de expansão

            dados.append({
                'UF': uf,
                'Area_Plantada_Ha': area_plantada,
                'Produtividade_Ton_Ha': produtividade,
                'Producao_Total_Ton': producao_total,
                'Chuva_Anual_mm': chuva_mm,
                'Teor_Argila_Solo': teor_argila,
                'Nivel_Tecnologico': tecnologia_nivel,
                'Area_Potencial_Expansao_Ha': area_degradada_recuperavel
            })
            
        return pd.DataFrame(dados)
