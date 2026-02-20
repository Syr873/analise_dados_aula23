# pip install polars
# import pandas as pd
import polars as pl 
from datetime import datetime

ENDERECO_DADOS = './../DADOS/'

# Obtendo os dados e concatenando os meses
try:
    inicio = datetime.now()
    print('Obtendo Dados...')

    df_bolsa_familia = None # Variável de controle
    lista_arquivos = ['202501_NovoBolsaFamilia.csv', '202502_NovoBolsaFamilia.csv']

    for arquivo in lista_arquivos:
        print(f'Lendo o mês: {arquivo}')

        df = pl.read_csv(ENDERECO_DADOS + arquivo, separator=';', encoding='iso-8859-1')
        
        if df_bolsa_familia is None:
            df_bolsa_familia = df
        else:
            df_bolsa_familia = pl.concat([df_bolsa_familia, df])

    del df

    print(df_bolsa_familia)
    print(df_bolsa_familia.shape)
    print(df_bolsa_familia.columns)


    fim = datetime.now()
    print(f'Tempo de execução: {fim - inicio}')




except Exception as e:
    print(f'Erro ao obter Dados {e}')