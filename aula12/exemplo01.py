# pip install polars
import polars as pl 
from datetime import datetime

ENDERECO_DADOS = './../DADOS/202501_NovoBolsaFamilia.csv'

try:
    inicio = datetime.now()
    print('Obtendo dados...')
    
    # Pandas
    # df_bolsa_familia = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')

    # Polars
    df_bolsa_familia = pl.read_csv(ENDERECO_DADOS, separator=';', encoding='iso-8859-1')

    print(df_bolsa_familia.head())
    fim = datetime.now()
    print(f'Tempo total de Execução: {fim - inicio}')
    # Tempo total de Execução: 0:00:23.108535 -> Pandas
    # Tempo total de Execução: 0:00:28.683352 -> Polars

except Exception as e:
    print('Erro ao obter dados', e)
