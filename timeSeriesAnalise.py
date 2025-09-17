import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('dados/dados-rn.csv')

df.ano = pd.to_datetime(df.ano, format= '%Y')

df.set_index('ano', inplace=True)

df['incremento_semana'] = pd.to_timedelta(df['semana'] - 1, unit='W') 

df.index += df['incremento_semana']

df = df.drop(['semana', 'incremento_semana'], axis=1)
dengue = df[df['tipo'] == 'dengue'].copy()
chikungunya = df[df['tipo'] == 'chikungunya'].copy()
zika = df[df['tipo'] == 'zika'].copy()

dengue.n_casos.plot(figsize=(4, 4))
chikungunya.n_casos.plot(figsize=(4, 4))
zika.n_casos.plot(figsize=(4, 4))
plt.title('Series Temporais das arboviroses')
plt.legend(['Dengue', 'chikungunya', 'zika'])
plt.grid()
plt.show()

dengue.n_casos.rolling(6).mean().plot(figsize=(4, 4))
chikungunya.n_casos.rolling(6).mean().plot(figsize=(4, 4))
zika.n_casos.rolling(6).mean().plot(figsize=(4, 4))
plt.title('Tendência - média movel')
plt.legend(['Dengue', 'chikungunya', 'zika'])
plt.grid()
plt.show()

dengue.n_casos.diff(1).plot(figsize=(4, 4))
chikungunya.n_casos.diff(1).plot(figsize=(4, 4))
zika.n_casos.diff(1).plot(figsize=(4, 4))
plt.title('Sazonalidade ')
plt.legend(['Dengue', 'chikungunya', 'zika'])
plt.grid()
plt.show()


'''# Filtro comparativo
filtro = dengue.index.year == 2022 #coloque o ano
dengue[filtro].n_casos.diff().plot(figsize=(15, 7)) #A arbovirose
plt.show()'''