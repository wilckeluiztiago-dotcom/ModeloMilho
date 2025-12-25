# Modelo Estatístico de Expansão da Produção de Milho no Brasil

**Autor:** Luiz Tiago Wilcke  
**Versão:** 1.0.0

## Visão Geral

Este projeto consiste em um sistema avançado de modelagem estatística e espacial desenvolvido em Python para analisar, prever e otimizar a produção de milho no Brasil. O sistema utiliza dados sintéticos realistas, geometrias de estados, e uma bateria de 18 módulos interconectados para fornecer insights profundos sobre produtividade, logística e economia agrícola.

## Estrutura do Projeto

O sistema é modular e expansível, composto pelos seguintes componentes principais:

1.  **Núcleo de Dados**: Geração de dados estocásticos calibrados com a realidade brasileira (clima, solo, tecnologia).
2.  **Motor Geoespacial**: Integração com GeoJSON para plotagem de mapas reais do território brasileiro.
3.  **Estatística Avançada**:
    *   **Autocorrelação Espacial (Moran's I)**: Identificação de clusters regionais de alta/baixa produtividade.
    *   **Regressão Ponderada Geograficamente (GWR)**: Modelos locais que capturam heterogeneidade espacial.
    *   **Inferência Bayesiana**: Atualização de estimativas baseada em prioris nacionais e dados locais.
4.  **Modelagem Preditiva**:
    *   **Séries Temporais (ARIMA)**: Projeções de safra para os próximos 10 anos.
    *   **Simulação de Monte Carlo**: Análise de risco probabilístico de quebra de safra.
5.  **Otimização Econômica e Logística**: Algoritmos para cálculo de ROI e minimização de custos de frete para portos.

## Fundamentação Teórica e Equações

O modelo se baseia em diversas equações matemáticas rigorosas:

### 1. Índice Global de Moran (I)
Utilizado para medir a autocorrelação espacial da produtividade.

$$ I = \frac{N}{W} \frac{\sum_i \sum_j w_{ij} (x_i - \bar{x})(x_j - \bar{x})}{\sum_i (x_i - \bar{x})^2} $$

### 2. Regressão GWR (Estimador)
Para estimar coeficientes locais de impacto do clima e solo.

$$ \hat{\beta}(u_i, v_i) = (X^T W(u_i, v_i) X)^{-1} X^T W(u_i, v_i) y $$

Onde $W(u_i, v_i)$ é uma matriz de pesos espaciais baseada em um Kernel Gaussiano:

$$ w_{ij} = \exp \left( -\frac{1}{2} \left( \frac{d_{ij}}{b} \right)^2 \right) $$

### 3. Modelo de Aptidão do Solo (Logística)
Mapeia o teor de argila para um índice de aptidão entre 0 e 1.

$$ IAA = \frac{1}{1 + e^{-k(Argila - Argila_{ideal})}} $$

### 4. Atualização Bayesiana (Posterior Normal)
Refina a produtividade estimada combinando a média nacional (prior) com a observação local (likelihood).

$$ \mu_{post} = \frac{\tau_{prior}\mu_{prior} + \tau_{lik}x}{\tau_{prior} + \tau_{lik}} $$

$$ \sigma_{post} = \sqrt{\frac{1}{\tau_{prior} + \tau_{lik}}} $$

## Como Executar

### Pré-requisitos
O sistema requer Python 3.8+ e as seguintes bibliotecas (instaláveis via `pip install -r requirements.txt`):
- numpy
- pandas
- matplotlib
- seaborn
- scipy
- geopandas (opcional, mas recomendado para mapas)
- shapely (dependência do geopandas)

### Instalação

1. Clone o repositório ou extraia os arquivos.
2. Navegue até o diretório do projeto.
3. Instale as dependências:
   ```bash
   pip install numpy pandas matplotlib seaborn scipy geopandas shapely
   ```

### Execução da Simulação

Execute o script principal a partir do diretório raiz do projeto:

```bash
python3 src/principal.py
```

### Resultados

Os resultados serão gerados automaticamente na pasta `resultados/`, contendo:
- **Mapas (.png)**: Mapas de produção, produtividade, risco, e clusters.
- **Gráficos (.png)**: Rankings, dispersões e histogramas.
- **Relatórios (.csv e .txt)**: Tabelas detalhadas e sumário executivo.

---
*Este modelo foi desenvolvido com rigor acadêmico e técnico como uma demonstração de capacidades avançadas de análise de dados agronômicos.*
