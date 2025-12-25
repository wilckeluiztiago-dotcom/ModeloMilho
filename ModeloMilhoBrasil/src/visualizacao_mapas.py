import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import os
from configuracao import (
    DIRETORIO_RESULTADOS, COR_PRODUCAO_BAIXA, COR_PRODUCAO_ALTA, 
    TAMANHO_FIGURA_MAPA
)
from utilidades import log_mensagem

class VisualizacaoMapas:
    def __init__(self, gdf, df_dados):
        self.gdf = gdf
        self.df_dados = df_dados
        self.merged = None

    def preparar_dados(self):
        """Une os dados estatísticos com a geometria."""
        if self.gdf is None:
            log_mensagem("Geometria não disponível. Pulando geração de mapas reais.", "AVISO")
            return False
            
        # Merge baseado na coluna UF
        # Assumindo que o GeoJSON tem uma coluna 'sigla' ou similar.
        # O módulo geometria já padronizou para 'UF' ou tentou.
        
        # Vamos tentar garantir que o merge ocorra
        col_geo = 'UF' if 'UF' in self.gdf.columns else 'sigla'
        
        try:
            self.merged = self.gdf.merge(self.df_dados, left_on=col_geo, right_on='UF', how='left')
            return True
        except Exception as e:
            log_mensagem(f"Erro ao unir dados para mapa: {e}", "ERRO")
            return False

    def plotar_mapa_coropletico(self, coluna, titulo, nome_arquivo, cmap='YlOrRd'):
        """Gera um mapa coroplético colorido baseado em uma coluna numérica."""
        if self.merged is None:
            sucesso = self.preparar_dados()
            if not sucesso: return

        fig, ax = plt.subplots(1, 1, figsize=TAMANHO_FIGURA_MAPA)
        
        # Plot base
        self.merged.plot(column=coluna, cmap=cmap, linewidth=0.8, ax=ax, edgecolor='0.8', legend=True)
        
        ax.set_title(titulo, fontdict={'fontsize': '18', 'fontweight' : '3'})
        ax.axis('off')
        
        # Anotações (Labels dos estados)
        for idx, row in self.merged.iterrows():
            if hasattr(row.geometry, 'centroid'):
                plt.annotate(
                    text=row['UF'], 
                    xy=(row.geometry.centroid.x, row.geometry.centroid.y),
                    horizontalalignment='center',
                    fontsize=8,
                    color='black'
                )

        caminho_salvar = os.path.join(DIRETORIO_RESULTADOS, nome_arquivo)
        plt.savefig(caminho_salvar, dpi=300, bbox_inches='tight')
        plt.close()
        log_mensagem(f"Mapa salvo: {nome_arquivo}")

    def gerar_todos_mapas(self):
        """Gera a suite completa de mapas do modelo."""
        log_mensagem("Gerando mapas temáticos...")
        
        mapas_config = [
            ('Producao_Total_Ton', 'Produção Total de Milho por Estado (Ton)', 'mapa_producao_total.png', 'YlOrBr'),
            ('Produtividade_Ton_Ha', 'Produtividade Agrícola (Ton/Ha)', 'mapa_produtividade.png', 'Greens'),
            ('Chuva_Anual_mm', 'Precipitação Média Anual (mm)', 'mapa_precipitacao.png', 'Blues'),
            ('Indice_Aptidao_Solo', 'Aptidão do Solo (Índice)', 'mapa_solo.png', 'Oranges'),
            ('Moran_Local', 'Clusters Espaciais de Produção (Moran Local)', 'mapa_clusters_espaciais.png', 'coolwarm'),
            ('Area_Potencial_Expansao_Ha', 'Área com Potencial de Expansão (Ha)', 'mapa_expansao_potencial.png', 'Purples'),
            ('Risco_Quebra_Safra_Pct', 'Risco de Quebra de Safra (%)', 'mapa_risco.png', 'Reds'),
            ('ROI_Percentual', 'Retorno sobre Investimento Estimado (%)', 'mapa_roi.png', 'RdYlGn'),
            ('Custo_Logistico_Por_Ton', 'Custo Logístico de Escoamento (R$/Ton)', 'mapa_logistica.png', 'magma_r')
        ]
        
        for col, tit, arq, color in mapas_config:
            if col in self.df_dados.columns:
                self.plotar_mapa_coropletico(col, tit, arq, color)
            else:
                log_mensagem(f"Coluna {col} não encontrada para plotagem.", "AVISO")
