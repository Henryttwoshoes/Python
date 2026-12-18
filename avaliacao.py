import pandas as pd
import numpy as np


dados = pd.read_excel(r'C:\Users\pc-henrique\Documentos locais\Programação\Python\BC II_Ticket_Log_Dataset copy.xlsx')
print(dados)


df_bruto = pd.DataFrame(dados)

print(df_bruto.head())

print(df_bruto.info())

print(df_bruto)