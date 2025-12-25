import numpy as np
import pandas as pd

class OtimizacaoLogistica:
    def __init__(self):
        # Coordenadas aproximadas de principais portos (Lat, Lon)
        self.portos = {
            'Santos': (-23.96, -46.33),
            'Paranaguá': (-25.51, -48.50),
            'Itaqui': (-2.57, -44.36),
            'Santarém': (-2.44, -54.70)
        }

    def calcular_distancia(self, lat1, lon1, lat2, lon2):
        """Distância Haversine aproximada em km."""
        R = 6371
        phi1, phi2 = np.radians(lat1), np.radians(lat2)
        dphi = np.radians(lat2 - lat1)
        dlambda = np.radians(lon2 - lon1)
        
        a = np.sin(dphi/2)**2 + np.cos(phi1)*np.cos(phi2)*np.sin(dlambda/2)**2
        c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1-a))
        return R * c

    def otimizar_escoamento(self, df):
        """
        Determina o porto mais próximo e o custo de frete estimado para cada estado.
        """
        custo_km_ton = 0.50 # R$ por km por tonelada (exemplo)
        
        resultados_porto = []
        custos = []
        
        for idx, row in df.iterrows():
            if 'geometry' in df.columns:
                lat, lon = row.geometry.centroid.y, row.geometry.centroid.x
            else:
                # Centroide aproximado do Brasil se geometria falhar
                lat, lon = -15.0, -55.0 
            
            melhor_porto = None
            menor_distancia = float('inf')
            
            for porto, coords in self.portos.items():
                dist = self.calcular_distancia(lat, lon, coords[0], coords[1])
                if dist < menor_distancia:
                    menor_distancia = dist
                    melhor_porto = porto
            
            resultados_porto.append(melhor_porto)
            custo_total = menor_distancia * custo_km_ton * row['Producao_Total_Ton']
            custos.append(custo_total)
            
        df['Porto_Destino'] = resultados_porto
        df['Custo_Logistico_Total'] = custos
        df['Custo_Logistico_Por_Ton'] = np.array(custos) / df['Producao_Total_Ton']
        
        return df
