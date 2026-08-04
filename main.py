#Lista de produtos (Estoque)
estoque = {
    "P001": "Notebook",
    "P002": "Mouse",
    "P003": "Teclado",
    "P004": "Monitor",
    "P005": "Headset"
}
 
produtos = list(estoque.values())  # lista comum, usada para listar/ordenar/buscar
 
# ------------------------
# LISTAR PRODUTOS
# ------------------------
def listar_produtos():
    if len(produtos) == 0:
        print("\nNenhum produto cadastrado.")
        return
    print("\nProdutos Cadastrados:")
    for indice, produto in enumerate(produtos, start=1):
        print(f"{indice}. {produto}")
 
# ------------------------
# CADASTRAR PRODUTO
# ------------------------
def cadastrar_produto():
    novo_produto = input("Digite o nome do produto: ")
    novo_codigo = input("Digite o codigo do produto (EX: P006): ").upper()
    produtos.append(novo_produto)
    estoque[novo_codigo] = novo_produto
    print("Produto adicionado com sucesso!")
 
# ------------------------
# BUSCA LINEAR
# ------------------------
def buscar_produto():
    produto_procurado = input("\nDigite o produto que deseja procurar: ")
    encontrado = False
    for produto in produtos:
        if produto.lower() == produto_procurado.lower():
            encontrado = True
            break
 
    if encontrado:
        print("Produto Encontrado!")
    else:
        print("Produto não encontrado.")
 
# ------------------------
# BUSCA POR TABELA HASH (pelo código do produto)
# ------------------------
def buscar_por_codigo():
    codigo = input("\nDigite o código do produto: ").upper()
    produto = estoque.get(codigo)
    if produto:
        print(f"Produto encontrado: {produto}")
    else:
        print("Código não encontrado.")
 
# ------------------------
# SELECTION SORT
# ------------------------
def ordenar_produtos():
    for i in range(len(produtos)):
        menor = i
        for j in range(i + 1, len(produtos)):
            if produtos[j].lower() < produtos[menor].lower():
                menor = j
        produtos[i], produtos[menor] = produtos[menor], produtos[i]
    print("Produtos ordenados com sucesso!")
 
# ------------------------
# BUSCA BINÁRIA (recursiva) - só funciona em lista ordenada
# ------------------------
def buscar_binario(lista, alvo, inicio=0, fim=None):
    if fim is None:
        fim = len(lista) - 1
 
    if inicio > fim:
        return -1  # caso base: não encontrou
 
    meio = (inicio + fim) // 2
 
    if lista[meio].lower() == alvo.lower():
        return meio
    elif lista[meio].lower() < alvo.lower():
        return buscar_binario(lista, alvo, meio + 1, fim)  # chama a si mesma
    else:
        return buscar_binario(lista, alvo, inicio, meio - 1)  # chama a si mesma
 
 
def buscar_produto_binario():
    ordenar_produtos()  # a busca binária exige a lista ordenada
    produto_procurado = input("\nDigite o produto que deseja buscar: ")
    posicao = buscar_binario(produtos, produto_procurado)
    if posicao != -1:
        print(f"Produto encontrado na posição {posicao + 1} da lista ordenada!")
    else:
        print("Produto não encontrado.")
 
# ------------------------
# REMOVER PRODUTO
# ------------------------
def remover_produto():
    nome_produto = input("\nDigite o produto que deseja remover: ")
    encontrado = False
    for produto in produtos:
        if produto.lower() == nome_produto.lower():
            produtos.remove(produto)
            encontrado = True
            print("Produto removido com sucesso!")
            break
 
    if not encontrado:
        print("Produto não localizado.")
 
# ------------------------
# MENU PRINCIPAL
# ------------------------
while True:
    print("\n========================")
    print("      LOJA VIRTUAL")
    print("========================")
    print("1 - Listar produtos")
    print("2 - Cadastrar produto")
    print("3 - Buscar produto (busca linear)")
    print("4 - Buscar produto por código (tabela hash)")
    print("5 - Ordenar produtos")
    print("6 - Buscar produto (busca binária)")
    print("7 - Remover produto")
    print("0 - Sair")
    opcao = input("\nEscolha uma opção: ")
    if opcao == "1":
        listar_produtos()
    elif opcao == "2":
        cadastrar_produto()
    elif opcao == "3":
        buscar_produto()
    elif opcao == "4":
        buscar_por_codigo()
    elif opcao == "5":
        ordenar_produtos()
    elif opcao == "6":
        buscar_produto_binario()
    elif opcao == "7":
        remover_produto()
    elif opcao == "0":
        print("\nSistema encerrado.")
        break
    else:
        print("\nOpção inválida.")