# Analisador de Gastos Pessoais

## Visão Geral

Este projeto é uma solução simples e prática para organizar e analisar gastos pessoais a partir de um arquivo CSV. A ideia central é transformar dados brutos em informações úteis, permitindo identificar onde o dinheiro foi gasto e em que período houve maior concentração de despesas.

## Problema de Negócio

Muitas pessoas têm dificuldade em acompanhar seus gastos de forma organizada. Quando os registros ficam espalhados em planilhas, mensagens ou anotações manuais, fica difícil responder perguntas simples como:

- Quanto foi gasto em cada categoria?
- Em que mês ocorreu o maior volume de despesas?
- Quais tipos de gasto mais impactam o orçamento?

Este projeto resolve esse problema ao oferecer uma forma automatizada de ler, agrupar e resumir os dados de gastos.

## Solução Técnica

A solução foi desenvolvida em Python puro, utilizando recursos fundamentais da linguagem para processar os dados de forma clara e didática.

### O que o projeto faz

- Lê um arquivo CSV contendo registros de gastos.
- Extrai as informações de cada linha.
- Agrupa os valores por categoria.
- Identifica o mês com maior volume de despesas.
- Gera um relatório em formato de texto (.txt).

### Conceitos de Python utilizados

O projeto demonstra o uso de:

- Leitura de arquivos com `csv`
- Estruturas como `list` e `dict`
- Loops e condicionais
- Manipulação de strings
- Tratamento de valores numéricos com `float`
- Escrita de arquivos em texto

Essa abordagem reforça a compreensão de conceitos básicos de programação, além de mostrar como transformar dados em informação útil.

## Estrutura do Projeto

- `main.py`: script principal responsável por ler o CSV, processar os dados e gerar o relatório.
- `gastos.csv`: arquivo com os registros de despesas.
- `relatorio_gastos.txt`: relatório gerado com os resultados da análise.

## Formato do CSV

O arquivo `gastos.csv` deve seguir este formato:

```csv
Data,Categoria,Descricao,Valor
15/01/2026,Alimentacao,Mercado,450.50
20/01/2026,Transporte,Combustivel,150.00
```

Os campos esperados são:

- `Data`: data do gasto
- `Categoria`: categoria do gasto
- `Descricao`: descrição do item
- `Valor`: valor monetário

## Como Executar

### 1. Clone o repositório

```bash
git clone https://github.com/Lebron057/Projeto---analisador-de-gastos.git
cd Projeto---analisador-de-gastos
```

### 2. Prepare o arquivo CSV

Edite o arquivo `gastos.csv` e insira seus gastos seguindo o formato apresentado acima.

### 3. Execute o script

```bash
python main.py
```

### 4. Veja o resultado

O script gera o arquivo `relatorio_gastos.txt` com o resumo dos gastos.

## Exemplo de Saída

O relatório inclui:

- total gasto por categoria
- mês com maior volume de despesas

## Objetivo do Projeto

Este projeto foi desenvolvido para demonstrar, de forma prática, como transformar dados financeiros em uma análise útil utilizando Python, com foco em organização, clareza e automação.
