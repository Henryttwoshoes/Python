import pandas as pd
import matplotlib.pyplot as plt
import unicodedata
from pathlib import Path
from matplotlib.ticker import FuncFormatter


total_de_casos = r'C:\Users\pc-henrique\Documentos locais\Programação\Repositórios\Python\Planilhas de Analise de Dados\Dengue - separadas\Total de casos por ano.xlsx'

ocorrencia_por_raca = r'C:\Users\pc-henrique\Documentos locais\Programação\Repositórios\Python\Planilhas de Analise de Dados\Dengue - separadas\ocorrência por raça.xlsx'

casos_por_estado = r'C:\Users\pc-henrique\Documentos locais\Programação\Repositórios\Python\Planilhas de Analise de Dados\Dengue - separadas\Casos por Estado.xlsx'

caminho_de_salvamento = r'C:\Users\pc-henrique\Documentos locais\Programação\Repositórios\Python\Planilhas de Analise de Dados\extração de gráficos\Casos por Estado'


tabela = pd.read_excel(
    casos_por_estado,
    sheet_name='Casos por Estado',
    usecols='A:AB',
    skiprows=1,
    nrows=14,
    header=None,
)

estados = tabela.iloc[0, 1:].tolist()
estados = [
    'Rondonia',
    'Acre',
    'Amazonas',
    'Roraima',
    'Para',
    'Amapa',
    'Tocantins',
    'Maranhao',
    'Piaui',
    'Ceara',
    'Rio Grande do Norte',
    'Paraiba',
    'Pernambuco',
    'Alagoas',
    'Sergipe',
    'Bahia',
    'Minas Gerais',
    'Espirito Santo',
    'Rio de Janeiro',
    'Sao Paulo',
    'Parana',
    'Santa Catarina',
    'Rio Grande do Sul',
    'Mato Grosso',
    'Mato Grosso do Sul',
    'Goias',
    'Distrito Federal',
]
dados = tabela.iloc[1:].reset_index(drop=True)
anos = dados.iloc[:, 0].astype(int).astype(str)
pasta = Path(caminho_de_salvamento)
pasta.mkdir(parents=True, exist_ok=True)

# for indice, estado in enumerate(estados, start=1):
#     casos = dados.iloc[:, indice]
#     fig, ax = plt.subplots(figsize=(10, 7))
#     barras = ax.bar(anos, casos)
#     rotulos = [f'{valor:,.0f}'.replace(',', '.') for valor in casos]
#     ax.bar_label(barras, labels=rotulos, padding=3)
#     ax.set_title(f'Casos de Dengue nos últimos 12 anos - {estado}')
#     ax.set_xlabel('Ano')
#     ax.set_ylabel('Total de casos')
#     ax.tick_params(axis='x', labelrotation=45)
#     fig.tight_layout()

#     nome_arquivo = unicodedata.normalize('NFKD', estado).encode('ascii', 'ignore').decode('ascii')
#     if estado in ('Amapá', 'Paraná'):
#         nome_arquivo = estado
#     fig.savefig(pasta / f'{nome_arquivo}.png')
#     plt.close(fig)

totais_acumulados = dados.iloc[:, 1:].sum()
ranking = pd.DataFrame({
    'Estado': estados,
    'Casos acumulados': totais_acumulados.values,
}).sort_values('Casos acumulados', ascending=True)

fig_ranking, ax_ranking = plt.subplots(figsize=(12, 10))
barras_ranking = ax_ranking.barh(
    ranking['Estado'],
    ranking['Casos acumulados'],
)
rotulos_ranking = [
    f'{valor:,.0f}'.replace(',', '.')
    for valor in ranking['Casos acumulados']
]
ax_ranking.bar_label(barras_ranking, labels=rotulos_ranking, padding=4)
ax_ranking.set_title(
    f'Ranking de estados por casos acumulados ({anos.iloc[0]}–{anos.iloc[-1]})'
)
ax_ranking.set_xlabel('Total acumulado de casos')
ax_ranking.set_ylabel('Estado')
ax_ranking.xaxis.set_major_formatter(
    FuncFormatter(lambda valor, _: f'{valor:,.0f}'.replace(',', '.'))
)
ax_ranking.grid(axis='x', linestyle='--', alpha=0.4)
fig_ranking.tight_layout()
fig_ranking.savefig(pasta / 'ranking_casos_acumulados_por_estado.png', dpi=150, bbox_inches='tight')
plt.close(fig_ranking)