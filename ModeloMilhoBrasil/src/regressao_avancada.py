import numpy as np
import pandas as pd
from utilidades import log_mensagem

class RegressaoAvancada:
    def __init__(self, data_frame, var_dependente, vars_explicativas):
        self.df = data_frame
        self.y_col = var_dependente
        self.x_cols = vars_explicativas
        self.resultados_gwr = None

    def executar_gwr_simplificado(self, largura_banda=0.5):
        """
        Implementação simplificada (customizada) de GWR (Geographically Weighted Regression).
        Calcula coeficientes de regressão locais para cada ponto baseados em vizinhos ponderados.
        """
        log_mensagem("Iniciando Regressão GWR (Geographically Weighted Regression)...")
        
        X = self.df[self.x_cols].values
        # Adicionar intercepto
        X = np.hstack([np.ones((X.shape[0], 1)), X])
        y = self.df[self.y_col].values
        
        # Coordenadas (dummy se não existir geopandas, apenas para exemplo matemático)
        if 'geometry' in self.df.columns:
            coords = np.array(list(zip(self.df.geometry.centroid.x, self.df.geometry.centroid.y)))
        else:
            coords = np.random.rand(len(self.df), 2)
            
        n = len(y)
        k = X.shape[1]
        
        coeficientes = np.zeros((n, k))
        
        # Kernel Gaussiano: w_ij = exp( -0.5 * (d_ij / bandwidth)^2 )
        for i in range(n):
            distancias = np.linalg.norm(coords - coords[i], axis=1)
            pesos = np.exp(-0.5 * (distancias / largura_banda)**2)
            W = np.diag(pesos)
            
            # Estimador beta = (X^T W X)^-1 X^T W y
            try:
                XtW = X.T @ W
                XtWX = XtW @ X
                inverse = np.linalg.inv(XtWX)
                beta_local = inverse @ XtW @ y
                coeficientes[i] = beta_local
            except np.linalg.LinAlgError:
                coeficientes[i] = np.zeros(k) # Fallback para singularidade
                
        # Salvar resultados no DataFrame
        self.df['GWR_Intercept'] = coeficientes[:, 0]
        for idx, col in enumerate(self.x_cols):
             self.df[f'GWR_Coef_{col}'] = coeficientes[:, idx+1]
             
        log_mensagem("GWR concluído e parâmetros locais estimados.")
        return self.df
