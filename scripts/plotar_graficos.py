import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

os.makedirs('output', exist_ok=True)

# 1. Carregar e tratar base
df_ind = pd.read_csv('data/BC_indicadores_mensais.csv', sep=';', encoding='latin1')
df_ind = df_ind[df_ind['Data'] != 'Fonte'].copy()
df_ind.replace('-', np.nan, inplace=True)

for col in df_ind.columns[1:]:
    df_ind[col] = df_ind[col].astype(str).str.replace('.', '', regex=False).str.replace(',', '.', regex=False).astype(float)
    
df_ind['Data_dt'] = pd.to_datetime(df_ind['Data'], format='%m/%Y')

# 2. Selecionar colunas de interesse e ordenar por data
df = df_ind.rename(columns={
    df_ind.columns[5]: 'Despesa_Servicos_Culturais',
    df_ind.columns[8]: 'Despesa_Transferencias'
})
df = df.dropna(subset=['Despesa_Servicos_Culturais', 'Despesa_Transferencias'])
df = df.sort_values('Data_dt')

# 3. Criar médias móveis (3 meses) para suavizar as linhas
df['Servicos_MA3'] = df['Despesa_Servicos_Culturais'].rolling(window=3).mean()
df['Transf_MA3'] = df['Despesa_Transferencias'].rolling(window=3).mean()

# 4. Criar o Canvas do Gráfico
fig, axes = plt.subplots(2, 1, figsize=(12, 10), sharex=True)
fig.suptitle('Evolução das Despesas no Balanço de Pagamentos do Brasil\n(Impacto Histórico das Bets)', fontsize=16, fontweight='bold')

# --- Subplot 1: Serviços Culturais ---
ax1 = axes[0]
ax1.plot(df['Data_dt'], df['Despesa_Servicos_Culturais'], color='lightsteelblue', alpha=0.6, label='Dado Bruto Mensal')
ax1.plot(df['Data_dt'], df['Servicos_MA3'], color='navy', linewidth=2, label='Média Móvel (3 meses)')
ax1.set_title('Despesas com Serviços Culturais, Pessoais e Recreativos (US$ milhões)', fontsize=12)
ax1.set_ylabel('US$ milhões')
ax1.grid(True, linestyle='--', alpha=0.5)

# --- Subplot 2: Transferências Correntes ---
ax2 = axes[1]
ax2.plot(df['Data_dt'], df['Despesa_Transferencias'], color='lightcoral', alpha=0.6, label='Dado Bruto Mensal')
ax2.plot(df['Data_dt'], df['Transf_MA3'], color='darkred', linewidth=2, label='Média Móvel (3 meses)')
ax2.set_title('Renda Secundária: Outras Transferências - Despesas (US$ milhões)', fontsize=12)
ax2.set_ylabel('US$ milhões')
ax2.set_xlabel('Data')
ax2.grid(True, linestyle='--', alpha=0.5)

# 5. Adicionar os marcos legais (Linhas Verticais)
milestones = {
    pd.to_datetime('2018-12-01'): ('Lei 13.756/18\n(Liberação)', 'green'),
    pd.to_datetime('2020-11-01'): ('Início do Pix\n+ Pandemia', 'orange'),
    pd.to_datetime('2023-12-01'): ('Lei 14.790/23\n(Regulamentação)', 'purple')
}

for ax in axes:
    for date, (label, color) in milestones.items():
        ax.axvline(x=date, color=color, linestyle='--', linewidth=2, alpha=0.8)
        # Posicionar o texto próximo à linha
        ax.text(date + pd.Timedelta(days=30), ax.get_ylim()[1]*0.8, label, color=color, 
                fontsize=10, bbox=dict(facecolor='white', alpha=0.6, edgecolor='none'))
    ax.legend(loc='upper left')

# 6. Ajustar layout e salvar
plt.tight_layout()
plt.subplots_adjust(top=0.9)
plt.savefig('output/evolucao_impacto_bets.png', dpi=300, bbox_inches='tight')
plt.show()