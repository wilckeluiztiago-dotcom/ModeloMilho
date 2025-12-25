import sys
import os
import pandas as pd

# Adicionar o diretório atual ao path para importações
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from configuracao import DIRETORIO_RESULTADOS, DIRETORIO_DADOS
from utilidades import garantir_diretorios, log_mensagem

# Importação dos Módulos
from geometria_brasil import GeometriaBrasil
from base_dados import GeradorDados
from estatistica_espacial import EstatisticaEspacial
from regressao_avancada import RegressaoAvancada
from modelo_climatico import ModeloClimatico
from analise_solo import AnaliseSolo
from potencial_expansao import PotencialExpansao
from otimizacao_logistica import OtimizacaoLogistica
from series_temporais import SeriesTemporais
from analise_bayesiana import AnaliseBayesiana
from modelo_economico import ModeloEconomico
from analise_risco import AnaliseRisco
from visualizacao_mapas import VisualizacaoMapas
from visualizacao_graficos import VisualizacaoGraficos
from relatorio_numerico import RelatorioNumerico

def main():
    log_mensagem("=== INICIANDO SISTEMA DE MODELAGEM DE MILHO BRASIL ===")
    
    # 1. Preparação
    garantir_diretorios([DIRETORIO_DADOS, DIRETORIO_RESULTADOS])
    
    # 2. Dados e Geometria
    geo = GeometriaBrasil()
    gdf = geo.obter_geodataframe()
    
    gerador = GeradorDados()
    df = gerador.gerar_dataset_base()
    log_mensagem(f"Dados base gerados para {len(df)} estados.")
    
    # 3. Modelagem Estatística
    # Clima e Solo
    clima = ModeloClimatico()
    df = clima.simular_cenario(df, fenomeno='Neutro')
    
    solo = AnaliseSolo()
    df = solo.analisar_dataframe(df)
    
    # Estatística Espacial
    estatistica = EstatisticaEspacial(df, coluna_geometria='geometry' if gdf is not None else None)
    # Se tivermos geometria, vamos tentar passar o GeoDataFrame ou unir antes
    if gdf is not None:
        # Precisamos garantir a união para calculo espacial real, 
        # mas o modulo estatistica foi feito pra ser independente ou receber coords
        pass 
    
    # Para o cálculo de moran, vamos tentar passar o GDF merged dentro da classe se possível,
    # ou deixar o fallback de coords aleatórias se não tiver merged.
    # Vamos fazer o merge temporário aqui para extrair centroides se possível
    if gdf is not None:
        temp_gdf = gdf.merge(df, left_on='UF' if 'UF' in gdf.columns else 'sigla', right_on='UF')
        est_esp = EstatisticaEspacial(temp_gdf, coluna_geometria='geometry')
        df['Moran_Local'] = est_esp.calcular_moran_local()
        est_esp.calcular_moran_global()
    else:
        # Fallback
        est_esp = EstatisticaEspacial(df, coluna_geometria='None')
        df['Moran_Local'] = est_esp.calcular_moran_local()

    # Regressão GWR
    regressao = RegressaoAvancada(df, 'Produtividade_Ton_Ha', ['Chuva_Anual_mm', 'Teor_Argila_Solo', 'Nivel_Tecnologico'])
    df = regressao.executar_gwr_simplificado()

    # 4. Modelos de Negócio e Expansão
    expansao = PotencialExpansao()
    df = expansao.calcular_potencial(df)
    
    logistica = OtimizacaoLogistica()
    df = logistica.otimizar_escoamento(df)
    
    bayes = AnaliseBayesiana()
    df = bayes.atualizar_estimativas(df)
    
    economico = ModeloEconomico()
    df = economico.calcular_lucratividade(df)
    
    risco = AnaliseRisco()
    df = risco.executar_monte_carlo(df)
    
    # 5. Previsão Temporal
    temp = SeriesTemporais()
    df_futuro = temp.prever_producao_futura(df)
    
    # 6. Visualização e Relatórios
    # Mapas
    viz_mapas = VisualizacaoMapas(gdf, df)
    viz_mapas.gerar_todos_mapas()
    
    # Gráficos
    viz_graf = VisualizacaoGraficos(df)
    viz_graf.gerar_todos_graficos()
    
    # Relatórios
    relatorio = RelatorioNumerico(df, df_futuro)
    relatorio.gerar_todos_relatorios()
    
    log_mensagem("=== SISTEMA FINALIZADO COM SUCESSO ===")
    log_mensagem(f"Verifique os resultados em: {DIRETORIO_RESULTADOS}")

if __name__ == "__main__":
    main()
