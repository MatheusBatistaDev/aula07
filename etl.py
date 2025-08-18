import csv

path_arquivo = "vendas.csv"
def ler_csv(nome_do_arquivo_csv: str) -> list[dict]:
    """
    Lê um arquivo CSV e retorna uma lista de dicionários.
    
    :param nome_do_arquivo_csv: Caminho para o arquivo CSV a ser lido.
    :return: Lista de dicionários representando as linhas do CSV.
    """
    lista = []
    with open(nome_do_arquivo_csv, mode='r', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            lista.append(linha)
        
        return lista
    



def filtrar_produtos_nao_entregues(lista: list[dict]) -> list[dict]:
    """
    Filtra os produtos onde entrega = true
    """
    lista_com_produtos_filtrados = []
    for produto in lista:
        if produto.get("entregue") == 'true':
            lista_com_produtos_filtrados.append(produto)


    return lista_com_produtos_filtrados
    
    
lista_de_produtos = ler_csv(path_arquivo)
produtos_entregues = filtrar_produtos_nao_entregues(lista_de_produtos)  
print(produtos_entregues)

def somar_valores_dos_produtos(lista_com_produtos_filtrados: list[dict]) -> int:
    """
    Soma os valores de todos dos produtos na lista.
    
    """
    valor_total = 0
    for produto in lista_com_produtos_filtrados: 
            valor_total += int(produto.get("price"))
    return valor_total

lista_de_produtos = ler_csv(path_arquivo)
produtos_entregues = filtrar_produtos_nao_entregues(lista_de_produtos)  
valor_dos_produtos_entregues = somar_valores_dos_produtos(produtos_entregues)
print(valor_dos_produtos_entregues)
