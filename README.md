## O Impacto das "Bets" no Balanço de Pagamentos Brasileiro 🇧🇷💸

Este repositório contém os dados, scripts em Python e os resultados de um estudo econométrico que analisa o impacto da adoção de plataformas de apostas esportivas e cassinos online ("bets") na saída de dólares do Brasil.

O foco da pesquisa é quantificar a fuga de divisas através de duas rubricas principais do Balanço de Pagamentos do Banco Central do Brasil (BCB):

Serviços Culturais, Pessoais e Recreativos: Reflete o pagamento da taxa de serviço retida pelas plataformas sediadas no exterior.

Renda Secundária (Outras Transferências Correntes): Reflete o fluxo bruto de capital apostado enviado ao exterior (líquido de prêmios recebidos).

## 📂 Estrutura do Repositório
**data/:** Contém as séries históricas brutas baixadas do Banco Central do Brasil.

**BC_indicadores_mensais.csv:** Séries do Setor Externo e atividade econômica (IBC-Br).

**BC_taxa_selic.csv:** Histórico da meta da Taxa Selic (% a.a.).

**scripts/:** Códigos-fonte da pesquisa.

**modelagem_ols_impacto_bets.py:** Script principal contendo a limpeza dos dados e os modelos de regressão linear (OLS).

**plotar_graficos.py:** Script responsável pela geração da visualização das médias móveis e marcos legais.

**output/:** Resultados gerados pelo modelo.

**Tabelas de coeficientes** em .csv e .tex (LaTeX) para os modelos com e sem correção de autocorrelação, testando quebras estruturais em 2018, 2020 e 2023.

**evolucao_impacto_bets.png:** Gráfico plotando o impacto histórico e a rampa de crescimento das despesas.

## 🔬 Metodologia
O estudo utiliza modelagem por Mínimos Quadrados Ordinários (OLS) com estimadores robustos à heterocedasticidade e autocorrelação (HAC / Newey-West de 12 lags), adequados para séries temporais financeiras.

Para isolar o efeito das bets, o modelo é controlado por variáveis macroeconômicas:

**IBC-Br:** Proxy para a renda disponível das famílias e atividade econômica.

**Taxa Selic:** Custo de oportunidade do capital no período.

Foram testados modelos de quebra estrutural simples (Dummies de intercepto) e modelos de "Rampa de Adoção" (Interação da Dummy com a Tendência Temporal) considerando os principais marcos do setor:

**Dez/2018:** Lei 13.756/18 (Descriminalização/Liberação das cotas fixas).

**Dez/2020:** Adoção em massa do Pix + Efeito Pandemia.

**Dez/2023:** Lei 14.790/23 (Regulamentação e Tributação).

## 📈 Principais Conclusões
**Adoção em Rampa (Curva S), não um Choque:** Os testes estatísticos rejeitam a hipótese de que o mercado explodiu do dia para a noite após as sanções das leis. Em vez disso, o Balanço de Pagamentos sofreu uma deterioração estrutural e gradual, impulsionada pela inovação tecnológica (Pix) e pela digitalização a partir de 2020.

**Impacto Multimilionário Inercial:** No modelo de rampa com controle, a série de transferências correntes passou a apresentar uma inclinação positiva acentuada, drenando milhões de dólares mensais adicionais devido à consolidação do comportamento de aposta do brasileiro.

**A Lei de 2023 foi Reativa:** O modelo mostra que em dezembro de 2023 o nível de saída de dólares já estava consolidado em um platô elevado. A regulamentação operou sobre um mercado que já havia causado seu impacto máximo nas contas externas.

## 🚀 Como Executar
Para reproduzir o estudo na sua máquina:

Clone este repositório.

Certifique-se de ter as bibliotecas necessárias instaladas:

pip install pandas numpy statsmodels matplotlib

Execute a modelagem econométrica:

python scripts/modelagem_ols_impacto_bets.py

Gere a visualização dos dados:

python scripts/plotar_graficos.py