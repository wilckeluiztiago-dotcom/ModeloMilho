import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os
from configuracao import DIRETORIO_RESULTADOS
from utilidades import log_mensagem

class VisualizacaoGraficos:
    def __init__(self, df):
        self.df = df
        sns.set_theme(style="whitegrid")

    def plotar_ranking_producao(self):
        """Gráfico de barras dos maiores produtores."""
        plt.figure(figsize=(14, 8))
        
        df_sorted = self.df.sort_values('Producao_Total_Ton', ascending=False)
        
        sns.barplot(x='Producao_Total_Ton', y='UF', data=df_sorted, palette='viridis')
        
        plt.title('Ranking de Produção de Milho por Estado', fontsize=16)
        plt.xlabel('Produção Total (Toneladas)', fontsize=12)
        plt.ylabel('Estado', fontsize=12)
        
        plt.tight_layout()
        plt.savefig(os.path.join(DIRETORIO_RESULTADOS, 'grafico_ranking_producao.png'))
        plt.close()

    def plotar_dispersao_chuva_produtividade(self):
        """Scatter plot relacionando chuva e produtividade."""
        plt.figure(figsize=(10, 6))
        
        sns.scatterplot(
            data=self.df, x='Chuva_Anual_mm', y='Produtividade_Ton_Ha', 
            size='Area_Plantada_Ha', hue='Regiao' if 'Regiao' in self.df.columns else 'UF',
            sizes=(50, 500), alpha=0.7, palette='deep'
        )
        
        # Linha de tendência
        sns.regplot(data=self.df, x='Chuva_Anual_mm', y='Produtividade_Ton_Ha', scatter=False, color='red', ci=None)
        
        plt.title('Correlação: Precipitação vs Produtividade', fontsize=16)
        plt.tight_layout()
        plt.savefig(os.path.join(DIRETORIO_RESULTADOS, 'grafico_dispersao_chuva.png'))
        plt.close()

    def plotar_comparativo_expansao(self):
        """Gráfico comparando produção atual vs potencial expandida."""
        if 'Producao_Expandida_Ton' not in self.df.columns: return

        plt.figure(figsize=(14, 8))
        
        df_melted = self.df.melt(
            id_vars=['UF'], 
            value_vars=['Producao_Total_Ton', 'Producao_Expandida_Ton'],
            var_name='Cenario', value_name='Producao'
        )
        
        sns.barplot(x='UF', y='Producao', hue='Cenario', data=df_melted, palette='muted')
        
        plt.title('Potencial de Expansão da Produção por Estado', fontsize=16)
        plt.xticks(rotation=45)
        plt.legend(title='Cenário')
        plt.tight_layout()
        plt.savefig(os.path.join(DIRETORIO_RESULTADOS, 'grafico_comparativo_expansao.png'))
        plt.close()

    def plotar_histograma_risco(self):
        """Distribuição do risco de quebra de safra."""
        if 'Risco_Quebra_Safra_Pct' not in self.df.columns: return

        plt.figure(figsize=(10, 6))
        sns.histplot(self.df['Risco_Quebra_Safra_Pct'], kde=True, bins=10, color='red')
        plt.title('Distribuição de Risco de Quebra de Safra nos Estados', fontsize=16)
        plt.xlabel('Risco (%)')
        plt.savefig(os.path.join(DIRETORIO_RESULTADOS, 'grafico_distribuicao_risco.png'))
        plt.close()

    def gerar_todos_graficos(self):
        log_mensagem("Gerando gráficos estatísticos...")
        self.plotar_ranking_producao()
        self.plotar_dispersao_chuva_produtividade()
        self.plotar_comparativo_expansao()
        self.plotar_histograma_risco()
