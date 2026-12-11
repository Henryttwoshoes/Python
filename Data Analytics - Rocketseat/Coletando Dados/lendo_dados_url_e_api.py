import pandas as pd
import requests

url = "https://catfact.ninja/facts"

resposta = requests.get(url)
dados = resposta.json()

print(dados)
print()
print()
print()
df_api = pd.DataFrame([dados])
print(df_api.head())