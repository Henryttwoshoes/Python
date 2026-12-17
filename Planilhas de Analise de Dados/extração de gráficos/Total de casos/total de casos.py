import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from pathlib import Path


total_de_casos = (
    Path(__file__).resolve().parents[2]
    / 'Dengue - separadas'
    / 'Total de casos por ano.xlsx'
)

dados = pd.read_excel(
    total_de_casos,
    sheet_name='Total de casos',
    usecols='A:B',
    skiprows=3,
    nrows=13,
    header=None,
    names=['Ano', 'Casos'],
)

dados['Ano'] = dados['Ano'].astype(int)
dados['Casos'] = pd.to_numeric(dados['Casos'], errors='coerce')

plt.figure(figsize=(10, 7))
linha = plt.plot(
    dados['Ano'],
    dados['Casos'],
    marker='o',
    linewidth=2.5,
    markersize=7,
    color='#1f77b4',
)

deslocamentos = {
    2014: (8, 8),
    2015: (-8, 8),
    2016: (8, -18),
    2017: (0, -18),
    2018: (0, 8),
    2019: (-8, 8),
    2020: (0, -18),
    2021: (0, 8),
    2022: (-8, 8),
    2023: (0, 10),
    2024: (8, 8),
    2025: (0, -18),
    2026: (0, 8),
}

for ano, casos in zip(dados['Ano'], dados['Casos']):
    if pd.notna(casos):
        dx, dy = deslocamentos.get(int(ano), (0, 8))
        plt.annotate(
            f'{casos:,.0f}'.replace(',', '.'),
            (ano, casos),
            textcoords='offset points',
            xytext=(dx, dy),
            ha='center',
            fontsize=9,
            bbox={'boxstyle': 'round,pad=0.15', 'fc': 'white', 'ec': 'none', 'alpha': 0.85},
        )

plt.title('Total de casos por ano')
plt.xlabel('Ano')
plt.ylabel('Total de casos')
plt.xticks(dados['Ano'], rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.gca().yaxis.set_major_formatter(
    FuncFormatter(lambda valor, _: f'{valor:,.0f}'.replace(',', '.'))
)
plt.tight_layout()
plt.savefig(Path(__file__).with_name('Histórico total de casos.png'), dpi=150)
plt.show()