import pandas as pd

df_clientes = pd.read_csv(r"Data Analytics - Rocketseat\Coletando Dados\clientes_dataset.csv")


print(df_clientes.shape)

print(df_clientes.columns)

print()
df_clientes.info()
print()
print(df_clientes.describe())

df_tratado = df_clientes.copy()

df_tratado['data_ultima_compra'] = pd.to_datetime(df_tratado['data_ultima_compra'], format='mixed')

print()
df_tratado.info()

print(df_tratado.head)