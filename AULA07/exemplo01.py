import pandas as pd
import numpy as np



# obtendo os dados
try:
    print("Obtendo os dados....")
    
    ENDERECO_DADOS = "https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv"
    
    # iso-8859-1 | utf-8 | latin1 | cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=";", encoding="iso-8859-1")
    
    
    # delimitando as variáveis
    df_roubo_veiculo = df_ocorrencias[["munic", "roubo_veiculo"]]
    
    # agrupando e quantificando as variáveis quantitativas
    df_roubo_veiculo = df_roubo_veiculo.groupby("munic", as_index=False)["roubo_veiculo"].sum()
    
    # ordenando em descrescente
    df_roubo_veiculo = df_roubo_veiculo.sort_values(by="roubo_veiculo", ascending=False)

    
    
    # print(df_roubo_veiculo)    
    
    
except Exception as e:
    print(f"Erro ao obter os dados: {e}")
    
    
    
# Obtendo informações
try:
    print("Obtendo informações a cerca dos roubos de veiculos.....")
    array_roubo_veiculo = np.array(df_roubo_veiculo["roubo_veiculo"])
    
    media_roubo_veiculo = np.mean(array_roubo_veiculo)
    # print(media_roubo_veiculo)
    
    mediana_roubo_veiculo = np.median(array_roubo_veiculo)
    # print(mediana_roubo_veiculo)
    
    distancia = abs((media_roubo_veiculo - mediana_roubo_veiculo) / mediana_roubo_veiculo * 100)
    # print(distancia)
    
    print("\nMedidas de Tendência Central")
    print(40*"=")
    print(f"Média: {media_roubo_veiculo}")
    print(f"Mediana: {mediana_roubo_veiculo}")
    print(f"Distância entre média e mediana: {distancia}%")
    
    # Obtendo os quartis
    q1 = np.quantile(array_roubo_veiculo, 0.25)
    q2 = np.quantile(array_roubo_veiculo, 0.50) # igual a mediana
    q3 = np.quantile(array_roubo_veiculo, 0.75)
    
    print("\nMedidas de Posição")
    print(40*"=")
    print(f"Q1: {q1}")
    print(f"Q2: {q2}")
    print(f"Q3: {q3}")
    
    

except Exception as e:
    print(f"Erro ao calcular as informações......") 