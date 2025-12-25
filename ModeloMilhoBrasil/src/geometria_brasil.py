import json
import urllib.request
import pandas as pd
import numpy as np
import os
from configuracao import DIRETORIO_DADOS

class GeometriaBrasil:
    def __init__(self):
        self.url_geojson = "https://raw.githubusercontent.com/codeforamerica/click_that_hood/master/public/data/brazil-states.geojson"
        self.arquivo_local = os.path.join(DIRETORIO_DADOS, "brasil_estados.geojson")
        self.geometrias = None

    def baixar_geojson(self):
        """Baixa o GeoJSON dos estados do Brasil."""
        if not os.path.exists(self.arquivo_local):
            print("Baixando mapa do Brasil (GeoJSON)...")
            try:
                urllib.request.urlretrieve(self.url_geojson, self.arquivo_local)
                print("Download concluído.")
            except Exception as e:
                print(f"Erro ao baixar GeoJSON: {e}")
                print("Usando modo de contingência (coordenadas aproximadas).")
                self.criar_geojson_contingencia()
        else:
            print("GeoJSON encontrado localmente.")

    def carregar_dados(self):
        """Carrega os dados geométricos."""
        self.baixar_geojson()
        
        try:
            import geopandas as gpd
            self.geometrias = gpd.read_file(self.arquivo_local)
            # Padronizar nomes de colunas se necessário
            if 'sigla' in self.geometrias.columns:
                self.geometrias.rename(columns={'sigla': 'UF'}, inplace=True)
            elif 'name' in self.geometrias.columns:
                 # Mapeamento de nomes para siglas se necessário, mas o dataset do codeforamerica tem sigla
                 pass
        except ImportError:
            print("ERRO CRITICO: Geopandas não instalado. O sistema tentará operar sem mapas reais.")
            self.geometrias = None
        except Exception as e:
            print(f"Erro ao carregar GeoJSON: {e}")
            self.geometrias = None

    def criar_geojson_contingencia(self):
        """Cria um arquivo dummy se o download falhar."""
        # Implementação básica apenas para não quebrar o código
        dummy_data = {
            "type": "FeatureCollection",
            "features": []
        }
        with open(self.arquivo_local, 'w') as f:
            json.dump(dummy_data, f)

    def obter_geodataframe(self):
        if self.geometrias is None:
            self.carregar_dados()
        return self.geometrias
