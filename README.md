# Limpeza Automatizada de Dados com Python e Pandas

## Sobre o Projeto
Este projeto tem como objetivo automatizar a limpeza e a padronização de relatórios exportados de sistemas legados. É comum que esses arquivos venham com erros, como dados duplicados, formatos de data inconsistentes e valores financeiros lidos como texto. 

O script resolve esses problemas estruturais, entregando uma base de dados limpa e pronta para ser consumida por ferramentas de BI (como Power BI) ou importada para bancos de dados relacionais (como PostgreSQL).

## Tecnologias Utilizadas
* Python 3
* Pandas (para manipulação e tratamento dos dados)
* NumPy (para lidar com valores nulos)

## O Que o Código Faz
O fluxo de tratamento realiza as seguintes etapas:
1. Remove linhas duplicadas.
2. Padroniza textos, removendo espaços extras e convertendo tudo para letras maiúsculas.
3. Converte valores financeiros que estão em formato de texto para formato numérico (float).
4. Padroniza as colunas de data para o formato universal AAAA-MM-DD.
5. Remove registros corrompidos ou que não possuem a informação chave (código do processo).

## Como Executar
1. Instale as bibliotecas necessárias rodando o comando:
   ```bash
   pip install pandas numpy