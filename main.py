import csv

def extrair_dados(caminho_arquivo):
    """Lê o arquivo CSV de gastos e retorna uma lista de dicionários."""
    dados = []

    # O encoding='utf-8' previne erros de acentuação no Windows/Linux
    # mode='r'
        # Define o modo de abertura.
        # "r" → leitura (Read)
        # "w" → escrita (Write)
        # "a" → adicionar conteúdo (Append)
    with open(caminho_arquivo, mode='r', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            dados.append(linha)
    
    return dados

def transformar_dados(dados_brutos):
    """Calcula os totais por categoria e identifica o mês mais caro."""
    total_categoria = {}
    total_mes = {}
    
    for gasto in dados_brutos:
        # 1. Extrair os valores (Ajuste as chaves conforme o cabeçalho do seu CSV)
        categoria = gasto['Categoria']
        # Converte o valor de string para float para permitir cálculos
        valor = float(gasto['Valor'])

        # 2. Isolar o mês. Assumindo o formato 'DD/MM/AAAA', os caracteres [3:10] pegam o 'MM/AAAA'
        data_completa = gasto['Data']
        mes_ano = data_completa[3:10]

        # 3. Acumular os valores nos dicionários
        # O método .get(chave, 0) retorna 0 se a chave ainda não existir
        total_categoria[categoria] = total_categoria.get(categoria, 0) + valor
        total_mes[mes_ano] = total_mes.get(mes_ano, 0) + valor

    # 4. Encontrar a chave (mês) com o maior valor no dicionário
    mes_mais_caro = max(total_mes, key=total_mes.get)
    valor_mes_caro = total_mes[mes_mais_caro]

    return total_categoria, mes_mais_caro, valor_mes_caro

def carregar_relatorio(caminho_saida, total_categoria, mes_mais_caro, valor_mes_caro):
    """Exporta os resultados formatados para um arquivo .txt."""
    with open(caminho_saida, mode='w', encoding='utf-8') as arquivo:
        arquivo.write("=== RELATÓRIO DE GASTOS PESSOAIS ===\n\n")

        arquivo.write("💰 TOTAL GASTO POR CATEGORIA:\n")
        for categoria, total in total_categoria.items():
            arquivo.write(f"- {categoria}: R$ {total:.2f}\n")

        arquivo.write(f"\n📈 MÊS COM MAIOR VOLUME DE DESPESAS:\n")
        arquivo.write(f"- {mes_mais_caro} (R$ {valor_mes_caro:.2f})\n")

def main():
    """Função principal que orquestra a execução do script."""
    arquivo_csv = 'gastos.csv'
    arquivo_txt = 'relatorio_gastos.txt'

    print("Iniciando a análise de gastos...")

    # Execução do pipeline
    dados = extrair_dados(arquivo_csv)
    categorias, mes_pico, valor_pico = transformar_dados(dados)
    carregar_relatorio(arquivo_txt, categorias, mes_pico, valor_pico)

    print(f"Sucesso! Relatório gerado em: {arquivo_txt}")

# Garante que o script só rode quando executado diretamente
if __name__ == "__main__":
    main()