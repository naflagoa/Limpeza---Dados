import pandas as pd
import numpy as np

def executar_pipeline_limpeza():
    print("Iniciando ETL (Extração, Tratamento e Carga)...")
    
    # 1. Leitura dos dados desorganizado
    try:
        df = pd.read_csv('dados_brutos_sistema.csv', sep=';', encoding='utf-8')
    except FileNotFoundError:
        print("Erro: O arquivo 'dados_brutos_sistema.csv' não foi encontrado. Execute o gerador primeiro.")
        return

    # 2. Tirando os duplicados
    df = df.drop_duplicates()

    # 3. Tratamento de Dados Ausentes
    # Remove linhas onde o identificador essencial (codigo_processo) está nulo
    df = df.dropna(subset=['codigo_processo'])

    # 4. Padronização de Textos
    
    df['codigo_processo'] = df['codigo_processo'].str.strip().str.upper()
    df['comarca_regiao'] = df['comarca_regiao'].str.strip().str.upper()

    # 5. Conversão de Valores Financeiros
   
    df['valor_custas'] = (
        df['valor_custas']
        .astype(str)
        .str.replace('R$', '', regex=False)
        .str.replace('.', '', regex=False)
        .str.replace(',', '.', regex=False)
        .str.strip()
    )
    # Força a conversão para numérico; strings corrompidas viram NaN, que substituímos por 0.0
    df['valor_custas'] = pd.to_numeric(df['valor_custas'], errors='coerce').fillna(0.0)

    # 6. Normalização de Formatos de Data
 
    df['data_limite'] = pd.to_datetime(df['data_limite'], errors='coerce', dayfirst=True)
    

    # 7. Exportação dos Dados já organizados
    df.to_csv('dados_higienizados_powerbi.csv', index=False, sep=';', encoding='utf-8')
    print("Pipeline finalizado! Arquivo 'dados_higienizados_powerbi.csv' pronto para consumo.")

if __name__ == "__main__":
    executar_pipeline_limpeza()