import numpy as np
import pandas as pd
from scipy.spatial.distance import pdist, squareform
from utilidades import log_mensagem

class EstatisticaEspacial:
    def __init__(self, daframe, coluna_geometria='geometry', coluna_valor='Producao_Total_Ton'):
        self.df = daframe
        self.coluna_geo = coluna_geometria
        self.coluna_val = coluna_valor
        self.pesos_espaciais = None
        self.moran_global = None

    def calcular_matriz_pesos(self):
        """
        Calcula a matriz de pesos espaciais (W) baseada na distância inversa entre centroides.
        Implementação manual para evitar dependência pesada de libpysal.
        """
        log_mensagem("Calculando matriz de pesos espaciais (W)...")
        
        # Calcular centroides
        try:
            # Assumindo que temos geometria via geopandas
            centroides = self.df[self.coluna_geo].centroid
            coords = np.array(list(zip(centroides.x, centroides.y)))
        except Exception:
            # Fallback para dados sintéticos se não houver geometria real
            log_mensagem("Geometria não detectada ou erro. Gerando coordenadas aleatórias para simulação.", "AVISO")
            coords = np.random.rand(len(self.df), 2) * 100

        # Distância Euclidiana
        distancias = squareform(pdist(coords))
        
        # Peso inverso da distância (1/d), com 0 na diagonal
        with np.errstate(divide='ignore'):
            pesos = 1.0 / distancias
        np.fill_diagonal(pesos, 0.0)
        
        # Normalização por linha
        soma_linhas = pesos.sum(axis=1)
        self.pesos_espaciais = pesos / soma_linhas[:, np.newaxis]
        
        return self.pesos_espaciais

    def calcular_moran_global(self):
        """
        Calcula o Índice Global de Moran (I).
        I = (N / W) * (Sum(Wij * (xi - x_mean) * (xj - x_mean)) / Sum((xi - x_mean)^2))
        """
        if self.pesos_espaciais is None:
            self.calcular_matriz_pesos()
            
        y = self.df[self.coluna_val].values
        y_scaled = y - np.mean(y)
        
        w = self.pesos_espaciais
        n = len(y)
        s0 = np.sum(w) # Soma de todos os pesos
        
        numerador = np.sum(w * np.outer(y_scaled, y_scaled))
        denominador = np.sum(y_scaled ** 2)
        
        self.moran_global = (n / s0) * (numerador / denominador)
        
        log_mensagem(f"Índice Global de Moran calculado: {self.moran_global:.4f}")
        return self.moran_global

    def calcular_moran_local(self):
        """
        Calcula o Índice Local de Moran (LISA) para cada região.
        Ii = (xi - x_mean) * Sum(Wij * (xj - x_mean)) / S^2
        """
        if self.pesos_espaciais is None:
            self.calcular_matriz_pesos()
            
        y = self.df[self.coluna_val].values
        y_mean = np.mean(y)
        y_scaled = y - y_mean
        m2 = np.sum(y_scaled**2) / len(y)
        
        lisa = (y_scaled / m2) * np.sum(self.pesos_espaciais * y_scaled, axis=1)
        
        self.df['Moran_Local'] = lisa
        return lisa
