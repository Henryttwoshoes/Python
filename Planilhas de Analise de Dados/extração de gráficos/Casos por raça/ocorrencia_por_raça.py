import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from pathlib import Path


ocorrencia_por_raca = r'C:\Users\pc-henrique\Documentos locais\Programação\Repositórios\Python\Planilhas de Analise de Dados\Dengue - separadas\ocorrência por raça.xlsx'
pasta_saida = Path(ocorrencia_por_raca).parents[1] / 'extração de gráficos' / 'Casos por raça'

tabela = pd.read_excel(
    ocorrencia_por_raca,
    sheet_name='Ocorrência por Raça',
    usecols='A:H',
    skiprows=1,
    nrows=14,
    header=None,
)

categorias = tabela.iloc[0, 1:-1].tolist()
categorias = ['Indígena' if categoria == 'Indigena' else categoria for categoria in categorias]
dados = tabela.iloc[1:].reset_index(drop=True)
anos = dados.iloc[:, 0].astype(int)
cores = plt.colormaps['tab10'].colors

# fig, ax = plt.subplots(figsize=(12, 7))
# for indice, categoria in enumerate(categorias):
#     ax.plot(
#         anos,
#         dados.iloc[:, indice + 1],
#         color=cores[indice],
#         marker='o',
#         linewidth=2,
#         label=categoria,
#     )

totais_por_raca = dados.iloc[:, 1:-1].sum()
ranking = pd.DataFrame({
    'Raça': categorias,
    'Casos acumulados': totais_por_raca.values,
}).sort_values('Casos acumulados', ascending=True)

pasta_saida.mkdir(parents=True, exist_ok=True)
fig_acumulado, ax_acumulado = plt.subplots(figsize=(12, 7))
cores_por_raca = dict(zip(categorias, cores[:len(categorias)]))
barras_acumulado = ax_acumulado.barh(
    ranking['Raça'],
    ranking['Casos acumulados'],
    color=[cores_por_raca[raca] for raca in ranking['Raça']],
)
rotulos_acumulados = [
    f'{valor:,.0f}'.replace(',', '.')
    for valor in ranking['Casos acumulados']
]
ax_acumulado.bar_label(barras_acumulado, labels=rotulos_acumulados, padding=4)
ax_acumulado.set_title(
    f'Ranking de casos acumulados por raça ({anos.iloc[0]}–{anos.iloc[-1]})'
)
ax_acumulado.set_xlabel('Total acumulado de casos')
ax_acumulado.set_ylabel('Raça')
ax_acumulado.xaxis.set_major_formatter(
    FuncFormatter(lambda valor, _: f'{valor:,.0f}'.replace(',', '.'))
)
ax_acumulado.grid(axis='x', linestyle='--', alpha=0.4)
fig_acumulado.tight_layout()
fig_acumulado.savefig(
    pasta_saida / 'ranking_casos_acumulados_por_raca.png',
    dpi=150,
    bbox_inches='tight',
)
plt.close(fig_acumulado)
