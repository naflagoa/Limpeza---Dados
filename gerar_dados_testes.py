import pandas as pd
import numpy as np

def criar_base_suja():
   
    dados = {
        'id_registro': [101, 102, 103, 103, 104, 105, 106], # Registro 103 está duplicado
        'codigo_processo': [' PROC2026-A ', 'PROC2026-B', 'PROC2026-C', 'PROC2026-C', 'PROC2026-D', np.nan, 'PROC2026-F'], # Espaços e um nulo
        'comarca_regiao': ['curitiba', 'londrina ', 'maringá', 'maringá', 'ponta grossa', 'CASCAVEL', 'curitiba'], # Case despadronizado
        'valor_custas': ['R$ 1.250,50', 'R$ 450,00', 'R$ 2.100,00', 'R$ 2.100,00', 'R$ 0,00', 'R$ 890,90', 'TEXTO_CORROMPIDO'], # Símbolos e erro
        'data_limite': ['07/06/2026', '2026-06-15', '12/06/2026', '12/06/2026', np.nan, '18/06/2026', '30/06/2026'] # Padrões de data misturados
    }
    
    df = pd.DataFrame(dados)
    df.to_csv('dados_brutos_sistema.csv', index=False, sep=';', encoding='utf-8')
    print("Arquivo 'dados_brutos_sistema.csv' gerado com sucesso para testes!")

if __name__ == "__main__":
    criar_base_suja()