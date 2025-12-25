import numpy as np
from configuracao import PRECO_TONELADA_MILHO_BRL, CUSTO_POR_HECTARE_BRL

class ModeloEconomico:
    def __init__(self):
        pass

    def calcular_lucratividade(self, df):
        """
        Calcula VPL e ROI da produção atual e expandida.
        """
        # Receita Bruta = Produção * Preço
        df['Receita_Bruta_BRL'] = df['Producao_Total_Ton'] * PRECO_TONELADA_MILHO_BRL
        
        # Custo Total = Área * Custo/Ha
        df['Custo_Total_BRL'] = df['Area_Plantada_Ha'] * CUSTO_POR_HECTARE_BRL
        
        # Lucro Líquido
        df['Lucro_Liquido_BRL'] = df['Receita_Bruta_BRL'] - df['Custo_Total_BRL']
        
        # ROI (Return on Investment) %
        df['ROI_Percentual'] = (df['Lucro_Liquido_BRL'] / df['Custo_Total_BRL']) * 100
        
        # Projeção Econômica da Expansão
        if 'Producao_Expandida_Ton' in df.columns:
             receita_exp = df['Producao_Expandida_Ton'] * PRECO_TONELADA_MILHO_BRL
             custo_exp = df['Area_Expandida_Ha'] * CUSTO_POR_HECTARE_BRL # Assume mesmo custo base
             df['Lucro_Potencial_Expansao_BRL'] = receita_exp - custo_exp
             
        return df
