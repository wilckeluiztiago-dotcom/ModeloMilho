import numpy as np

class AnaliseSolo:
    def __init__(self):
        pass

    def calcular_indice_aptidao(self, argila, materia_organica=None):
        """
        Calcula um Índice de Aptidão Agrícola (0 a 1) baseado em características do solo.
        
        Equação Logística de Aptidão:
        IAA = 1 / (1 + exp(-k * (Argila - Argila_Ideal)))
        """
        argila_ideal = 35.0 # % ideal de argila
        k = 0.1 # Coeficiente de inclinação
        
        iaa = 1.0 / (1.0 + np.exp(-k * (argila - argila_ideal)))
        
        # Penalidade se argila for muito alta (> 70%)
        penalidade = np.where(argila > 70, 0.8, 1.0)
        
        return iaa * penalidade

    def analisar_dataframe(self, df):
        df['Indice_Aptidao_Solo'] = self.calcular_indice_aptidao(df['Teor_Argila_Solo'])
        return df
