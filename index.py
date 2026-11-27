def limpa_tela ():
    import os
    os.system('cls')

def main():
    print("sistema inicializado com sucesso...")

    produto = {
        "codigo": "157",
        "nome": "Carro",
        "preco": 20,
        "quantidade": 2,
        "categoria": "Automovel" 
    }

    print("codigo:", produto["codigo"])
    print("nome:", produto["nome"])
    print("preco:", produto["preco"])
    print("quantidade:", produto["quantidade"])
    print("categoria:", produto["categoria"])

limpa_tela()
main()