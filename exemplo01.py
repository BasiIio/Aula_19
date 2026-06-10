import pandas as pd
import numpy as np
# obtendo os dados 

try:
    print("Obtendo os dados...")

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # iso-8859-1 | utf-8 | cp1252

    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep= ';', encoding = 'iso-8859-1')

    # delimitar as variáveis
    df_roubo_veiculo = df_ocorrencias[['munic', 'roubo_veiculo']]


    # agrupando e quantificando as variáveis quantitativas
    df_roubo_veiculo = df_roubo_veiculo.groupby('munic', as_index=False)['roubo_veiculo'].sum()

    #ordenando em ordem crescente

    df_roubo_veiculo = df_roubo_veiculo.sort_values(by = 'roubo_veiculo', ascending =False)



    print(df_roubo_veiculo)

except Exception as e:
    print(f"Erro ao obter os dado: {e}")

# Obtendo as informações
    
