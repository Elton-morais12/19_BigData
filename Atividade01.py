import pandas as pd 
import numpy as np 


try:
    print('Obtendo dados...')

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # 'utf-8', 'iso-8859-1', latin1, cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')

    # Delimitando as variáveis
    df_estelionato = df_ocorrencias[['mes_ano', 'estelionato']]

    # Agrupando e quantificando
    df_estelionato = df_estelionato.groupby(['mes_ano']).sum(['estelionato']).reset_index()
    print(df_estelionato.head())

except Exception as e:
    print(f'Erro ao obter dados {e}')

try:
    print('Obtendo informações de estelionato regional')

    array_estelionato = np.array(df_estelionato['estelionato'])

    # medidads de tendência central
    media = np.mean(array_estelionato)
    mediana = np.median(array_estelionato)
    distancia_media_mediana = (media - mediana) / mediana


    print(f'\nMédia: {media:.3f}')
    print(f'Mediana: {mediana}')
    print(f'Distância Média e Mediana: {distancia_media_mediana:.3f}')

except Exception as e:
    print(f'Erro ao obter informações... {e}')


# Obtendo medidas estatísticas
try:

    q1 = np.quantile(array_estelionato, .25)
    q2 = np.quantile(array_estelionato, .50)
    q3 = np.quantile(array_estelionato, .75)

    print('\nMedidas de Posição:')
    print(30*'=')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')

    # menores
    df_estelionato_concentracao_menores = df_estelionato[df_estelionato['estelionato'] < q1]

    # maiores
    df_estelionato_concentracao_maiores = df_estelionato[df_estelionato['estelionato'] > q3]

    print('\nMenores')
    print(30*'=')
    print(df_estelionato_concentracao_menores.sort_values(by='estelionato'))
    
    print('\nMaiores')
    print(30*'=')
    print(df_estelionato_concentracao_maiores.sort_values(by='estelionato', ascending=False))


   

except Exception as e:
    print(f'Erro ao obter as informações {e}')