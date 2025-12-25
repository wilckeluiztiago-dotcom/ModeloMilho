import numpy as np
import pandas as pd
from configuracao import SEMENTE_ALEATORIA

np.random.seed(SEMENTE_ALEATORIA)

class ModeloClimatico:
    def __init__(self):
        self.influencia_el_nino = {'Sul': 1.2, 'Nordeste': 0.7, 'Centro-Oeste': 0.9} # Fatores multiplicativos chuva
        self.influencia_la_nina = {'Sul': 0.8, 'Nordeste': 1.3, 'Centro-Oeste': 1.1}

    def simular_cenario(self, dados_base, fenomeno='Neutro'):
        """
        Simula o impacto de 'El Niño' ou 'La Niña' na produtividade.
        
        Equação de Impacto:
        Prod_ajustada = Prod_base * (1 + Sensibilidade * (Fator_Fenomeno - 1))
        """
        dados_simulados = dados_base.copy()
        
        fator_chuva = 1.0
        
        # Mapeamento simplificado de regiões (básico para exemplo)
        def get_regiao(uf):
            if uf in ['RS', 'SC', 'PR']: return 'Sul'
            if uf in ['BA', 'CE', 'MA', 'PB', 'PE', 'PI', 'RN', 'SE', 'AL']: return 'Nordeste'
            return 'Centro-Oeste' # Simplificação

        dados_simulados['Regiao'] = dados_simulados['UF'].apply(get_regiao)
        
        if fenomeno == 'El Niño':
            dados_simulados['Fator_Climatico'] = dados_simulados['Regiao'].map(self.influencia_el_nino).fillna(1.0)
        elif fenomeno == 'La Niña':
            dados_simulados['Fator_Climatico'] = dados_simulados['Regiao'].map(self.influencia_la_nina).fillna(1.0)
        else:
            dados_simulados['Fator_Climatico'] = 1.0
            
        # Impacto na produtividade (Modelo não-linear simples)
        # Produtividade cresce com chuva até certo ponto, depois cai (excesso de água)
        # Aqui modelamos como um ajuste percentual direto para simplificação sofisticada
        
        dados_simulados['Produtividade_Climatica'] = dados_simulados['Produtividade_Ton_Ha'] * dados_simulados['Fator_Climatico']
        
        # Adicionar ruído estocástico
        ruido = np.random.normal(1.0, 0.05, len(dados_simulados))
        dados_simulados['Produtividade_Climatica'] *= ruido
        
        return dados_simulados
