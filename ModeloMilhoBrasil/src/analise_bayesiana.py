import numpy as np
from scipy import stats

class AnaliseBayesiana:
    def __init__(self):
        pass

    def atualizar_estimativas(self, df):
        """
        Usa Inferência Bayesiana para refinar a estimativa de produtividade.
        Prior: Distribuição Normal baseada na média nacional.
        Likelihood: Dados observados de cada estado.
        Posterior: Conjugate Normal-Normal update.
        """
        media_nacional = df['Produtividade_Ton_Ha'].mean()
        std_nacional = df['Produtividade_Ton_Ha'].std()
        
        # Precisão do Prior (tau = 1/sigma^2)
        tau_prior = 1 / (std_nacional ** 2 + 1e-6)
        
        posteriores_medias = []
        posteriores_stds = []
        ic_inferior = []
        ic_superior = []
        
        for valor_obs in df['Produtividade_Ton_Ha']:
            # Assumimos um desvio padrão de medição (incerteza do dado)
            sigma_likelihood = 0.5 
            tau_likelihood = 1 / (sigma_likelihood ** 2)
            
            # Atualização Bayesiana (para n=1 observação por estado neste snapshot)
            # Mu_post = (tau_prior * Mu_prior + tau_lik * x) / (tau_prior + tau_lik)
            tau_posterior = tau_prior + tau_likelihood
            sigma_posterior = np.sqrt(1 / tau_posterior)
            
            mu_posterior = (tau_prior * media_nacional + tau_likelihood * valor_obs) / tau_posterior
            
            posteriores_medias.append(mu_posterior)
            posteriores_stds.append(sigma_posterior)
            
            # Intervalo de Credibilidade (95%)
            ci = stats.norm.interval(0.95, loc=mu_posterior, scale=sigma_posterior)
            ic_inferior.append(ci[0])
            ic_superior.append(ci[1])
            
        df['Produtividade_Bayesiana_Mean'] = posteriores_medias
        df['Produtividade_Bayesiana_Std'] = posteriores_stds
        df['Produtividade_IC_Inf'] = ic_inferior
        df['Produtividade_IC_Sup'] = ic_superior
        
        return df
