import os
import pandas as pd
import numpy as np
import statsmodels.api as sm

os.makedirs('output', exist_ok=True)

# 1. Carregar bases e alinhar encoding
df_ind = pd.read_csv('data/BC_indicadores_mensais.csv', sep=';', encoding='latin1')
df_ind = df_ind[df_ind['Data'] != 'Fonte'].copy()
df_ind.replace('-', np.nan, inplace=True)
for col in df_ind.columns[1:]:
    df_ind[col] = df_ind[col].astype(str).str.replace('.', '', regex=False).str.replace(',', '.', regex=False).astype(float)
df_ind['Data_dt'] = pd.to_datetime(df_ind['Data'], format='%m/%Y')
df_ind['Month_Year'] = df_ind['Data_dt'].dt.to_period('M')

df_selic = pd.read_csv('data/BC_taxa_selic.csv', sep=';', encoding='latin1')
df_selic = df_selic[df_selic['Data'] != 'Fonte'].copy()
col_selic = '432 - Taxa de juros - Meta Selic definida pelo Copom - % a.a.'
df_selic[col_selic] = df_selic[col_selic].astype(str).str.replace('.', '', regex=False).str.replace(',', '.', regex=False).astype(float)
df_selic['Data_dt'] = pd.to_datetime(df_selic['Data'], format='%d/%m/%Y')
df_selic['Month_Year'] = df_selic['Data_dt'].dt.to_period('M')
df_selic_monthly = df_selic.sort_values('Data_dt').groupby('Month_Year').last().reset_index()

df = pd.merge(df_ind, df_selic_monthly[['Month_Year', col_selic]], on='Month_Year', how='left')

# 2. Renomear e limpar as colunas em uso
df = df.rename(columns={
    df.columns[9]: 'IBC_Br',
    col_selic: 'Selic',
    df.columns[5]: 'Despesa_Servicos_Culturais',
    df.columns[8]: 'Despesa_Transferencias'
})
cols_to_check = ['IBC_Br', 'Selic', 'Despesa_Servicos_Culturais', 'Despesa_Transferencias']
df = df.dropna(subset=cols_to_check)

# 3. Criar a Tendência e a Quebra Estrutural (Interação/Rampa 2018)
df['Trend'] = np.arange(1, len(df) + 1)
df['Dummy_2018'] = (df['Data_dt'] >= '2018-12-01').astype(int)
df['Trend_x_Dummy2018'] = df['Trend'] * df['Dummy_2018']

X_rampa = sm.add_constant(df[['Trend', 'Dummy_2018', 'Trend_x_Dummy2018', 'IBC_Br', 'Selic']])

# 4. Ajustar Modelos HAC
m7 = sm.OLS(df['Despesa_Servicos_Culturais'], X_rampa).fit(cov_type='HAC', cov_kwds={'maxlags': 12})
m8 = sm.OLS(df['Despesa_Transferencias'], X_rampa).fit(cov_type='HAC', cov_kwds={'maxlags': 12})

# 5. Salvar resultados
def save_model_results(model, name_prefix):
    with open(f'output/{name_prefix}_summary.txt', 'w') as f:
        f.write(model.summary().as_text())
    df_coefs = model.summary2().tables[1]
    df_coefs.to_csv(f'output/{name_prefix}_coeficientes.csv')
    try:
        with open(f'output/{name_prefix}_tabela.tex', 'w') as f:
            f.write(model.summary().as_latex())
    except:
        pass

save_model_results(m7, 'Modelo7_Servicos_Rampa2018_HAC')
save_model_results(m8, 'Modelo8_Transferencias_Rampa2018_HAC')