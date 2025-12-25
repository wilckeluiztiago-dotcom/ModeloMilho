import numpy as np

class PotencialExpansao:
    def __init__(self):
        pass

    def calcular_potencial(self, df):
        """
        Estima a nova produção considerando a expansão para áreas degradadas.
        
        Equação de Expansão:
        Nova_Area = Area_Atual + (Area_Potencial * Fator_Conversao * Indice_Tecnologico)
        """
        fator_conversao_base = 0.6 # 60% da área potencial é economicamente viável
        
        # A tecnologia ajuda a converter mais área
        fator_conversao = fator_conversao_base * (df['Nivel_Tecnologico'] / 10.0)
        
        df['Area_Expandida_Ha'] = df['Area_Plantada_Ha'] + (df['Area_Potencial_Expansao_Ha'] * fator_conversao)
        
        # A produtividade na área nova tende a ser ligeiramente menor inicialmente (90% da consolidada)
        produtividade_media_ponderada = (
            (df['Area_Plantada_Ha'] * df['Produtividade_Ton_Ha']) + 
            ((df['Area_Expandida_Ha'] - df['Area_Plantada_Ha']) * df['Produtividade_Ton_Ha'] * 0.9)
        ) / df['Area_Expandida_Ha']
        
        df['Produtividade_Expandida_Ton_Ha'] = produtividade_media_ponderada
        df['Producao_Expandida_Ton'] = df['Area_Expandida_Ha'] * df['Produtividade_Expandida_Ton_Ha']
        
        df['Ganho_Producao_Ton'] = df['Producao_Expandida_Ton'] - df['Producao_Total_Ton']
        df['Crescimento_Percentual'] = (df['Ganho_Producao_Ton'] / df['Producao_Total_Ton']) * 100
        
        return df
