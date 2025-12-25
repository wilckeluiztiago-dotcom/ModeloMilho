import pandas as pd
import os
from configuracao import DIRETORIO_RESULTADOS
from utilidades import log_mensagem, formatar_numero_br

class RelatorioNumerico:
    def __init__(self, df, df_previsoes=None):
        self.df = df
        self.df_previsoes = df_previsoes

    def gerar_tabela_resumo(self):
        """Gera um CSV com as principais métricas consolidadas."""
        colunas_interesse = [
            'UF', 'Producao_Total_Ton', 'Area_Plantada_Ha', 'Produtividade_Ton_Ha',
            'Moran_Local', 'Area_Potencial_Expansao_Ha', 'Lucro_Liquido_BRL',
            'ROI_Percentual', 'Risco_Quebra_Safra_Pct'
        ]
        # Filtrar colunas que existem
        cols = [c for c in colunas_interesse if c in self.df.columns]
        
        df_resumo = self.df[cols].copy()
        
        caminho = os.path.join(DIRETORIO_RESULTADOS, 'tabela_resumo_indicadores.csv')
        df_resumo.to_csv(caminho, index=False, sep=';', decimal=',')
        log_mensagem(f"Tabela resumo salva: {caminho}")

    def gerar_relatorio_txt(self):
        """Gera um relatório descritivo em texto."""
        total_prod = self.df['Producao_Total_Ton'].sum()
        total_area = self.df['Area_Plantada_Ha'].sum()
        produtividade_media = total_prod / total_area if total_area > 0 else 0
        
        texto = []
        texto.append("============================================================")
        texto.append("   MODELO ESTATÍSTICO DE PRODUÇÃO DE MILHO - RELATÓRIO FINAL")
        texto.append("============================================================")
        texto.append(f"Produção Nacional Total: {formatar_numero_br(total_prod)} Toneladas")
        texto.append(f"Área Plantada Total: {formatar_numero_br(total_area)} Hectares")
        texto.append(f"Produtividade Média Nacional: {formatar_numero_br(produtividade_media)} Ton/Ha")
        texto.append("")
        
        if 'Producao_Expandida_Ton' in self.df.columns:
            total_exp = self.df['Producao_Expandida_Ton'].sum()
            incremento = total_exp - total_prod
            texto.append(f"Potencial de Produção Expandida: {formatar_numero_br(total_exp)} Toneladas")
            texto.append(f"Incremento Potencial: {formatar_numero_br(incremento)} Toneladas (+{(incremento/total_prod)*100:.2f}%)")
        
        texto.append("")
        texto.append("--- DESTAQUES ESTADUAIS ---")
        top_prod = self.df.nlargest(3, 'Producao_Total_Ton')
        for _, row in top_prod.iterrows():
            texto.append(f"Estado: {row['UF']} | Produção: {formatar_numero_br(row['Producao_Total_Ton'])} Ton")
            
        texto.append("")
        texto.append("--- ANÁLISE DE RISCO ---")
        if 'Risco_Quebra_Safra_Pct' in self.df.columns:
            media_risco = self.df['Risco_Quebra_Safra_Pct'].mean()
            texto.append(f"Risco Médio de Quebra de Safra no País: {media_risco:.2f}%")
            estado_mais_riscoso = self.df.loc[self.df['Risco_Quebra_Safra_Pct'].idxmax()]
            texto.append(f"Estado com Maior Risco: {estado_mais_riscoso['UF']} ({estado_mais_riscoso['Risco_Quebra_Safra_Pct']:.2f}%)")

        caminho = os.path.join(DIRETORIO_RESULTADOS, 'relatorio_executivo.txt')
        with open(caminho, 'w', encoding='utf-8') as f:
            f.write('\n'.join(texto))
        log_mensagem(f"Relatório de texto salvo: {caminho}")

    def gerar_todos_relatorios(self):
        log_mensagem("Gerando relatórios numéricos...")
        self.gerar_tabela_resumo()
        self.gerar_relatorio_txt()
        
        if self.df_previsoes is not None:
            caminho_prev = os.path.join(DIRETORIO_RESULTADOS, 'previsoes_futuras.csv')
            self.df_previsoes.to_csv(caminho_prev, index=False, sep=';', decimal=',')
            log_mensagem(f"Previsões futuras salvas: {caminho_prev}")
