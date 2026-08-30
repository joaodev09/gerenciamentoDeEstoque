# ============================================================
# SISTEMA DE GERENCIAMENTO DE ESTOQUE
# Projeto desenvolvido em Python
#
# Funcionalidades:
# - Cadastro de produtos
# - Edição e remoção de produtos
# - Entrada e saída de estoque
# - Alerta de estoque baixo
# - Consulta por ID, nome ou categoria
# - Relatório de estoque
# - Relatório de produtos com estoque baixo
# - Histórico de movimentações
# - Cálculo do valor total do estoque
#
# Conceitos utilizados:
# - Dicionários
# - Listas
# - Tuplas
# - Funções
# - Estruturas de repetição
# - Estruturas condicionais
# - Validação de dados
# ============================================================


# ------------------------------------------------------------
# CONFIGURAÇÕES DO SISTEMA
# ------------------------------------------------------------

# Dicionário principal que armazenará todos os produtos.
# O ID será utilizado como chave.
produtos = {}

# Lista que armazenará o histórico das movimentações.
historico = []

# Tupla contendo as categorias disponíveis no sistema.
# A utilização de uma tupla demonstra um dos conceitos
# solicitados no trabalho.
CATEGORIAS = (
    "Eletrônicos",
    "Informática",
    "Escritório",
    "Limpeza",
    "Alimentos",
    "Outros"
)


# ------------------------------------------------------------
# FUNÇÕES DE VALIDAÇÃO
# ------------------------------------------------------------

def ler_inteiro(mensagem, minimo=None):
    """
    Solicita ao usuário um número inteiro e valida a entrada.
    O parâmetro minimo permite definir um valor mínimo.
    """

    while True:
        try:
            valor = int(input(mensagem))

            if minimo is not None and valor < minimo:
                print(f"Digite um valor maior ou igual a {minimo}.")
            else:
                return valor

        except ValueError:
            print("Entrada inválida! Digite apenas números inteiros.")


def ler_float(mensagem, minimo=None):
    """
    Solicita ao usuário um número decimal e valida a entrada.
    """

    while True:
        try:
            # Permite que o usuário utilize vírgula ou ponto.
            entrada = input(mensagem).replace(",", ".")
            valor = float(entrada)

            if minimo is not None and valor < minimo:
                print(f"Digite um valor maior ou igual a {minimo}.")
            else:
                return valor

        except ValueError:
            print("Entrada inválida! Digite um número válido.")


def ler_texto(mensagem):
    """
    Solicita um texto e impede que o usuário deixe o campo vazio.
    """

    while True:
        texto = input(mensagem).strip()

        if texto:
            return texto

        print("Este campo não pode ficar vazio.")


def pausar():
    """
    Pausa o programa para facilitar a leitura das informações.
    """

    input("\nPressione ENTER para continuar...")


# ------------------------------------------------------------
# FUNÇÕES AUXILIARES
# ------------------------------------------------------------

def exibir_categorias():
    """
    Exibe as categorias disponíveis utilizando uma estrutura
    de repetição.
    """

    print("\nCategorias disponíveis:")

    for i, categoria in enumerate(CATEGORIAS, start=1):
        print(f"{i} - {categoria}")


def escolher_categoria():
    """
    Permite ao usuário escolher uma categoria da lista.
    """

    exibir_categorias()

    while True:
        opcao = ler_inteiro("Escolha o número da categoria: ")

        if 1 <= opcao <= len(CATEGORIAS):
            return CATEGORIAS[opcao - 1]

        print("Categoria inválida! Escolha uma opção disponível.")


def verificar_estoque_baixo(produto):
    """
    Verifica se o estoque atual está abaixo ou igual ao
    estoque mínimo estipulado.
    """

    return produto["quantidade"] <= produto["estoque_minimo"]


def formatar_preco(valor):
    """
    Formata um número para o padrão de moeda brasileira.
    """

    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ------------------------------------------------------------
# CADASTRO DE PRODUTOS
# ------------------------------------------------------------

def adicionar_produto():
    """
    Cadastra um novo produto no sistema.
    """

    print("\n" + "=" * 50)
    print("           CADASTRO DE PRODUTO")
    print("=" * 50)

    # Solicita o ID e verifica se já existe.
    while True:
        id_produto = ler_inteiro("Digite o ID do produto: ", 1)

        if id_produto in produtos:
            print("Esse ID já está cadastrado!")
        else:
            break

    nome = ler_texto("Nome do produto: ")

    categoria = escolher_categoria()

    quantidade = ler_inteiro(
        "Quantidade inicial em estoque: ",
        0
    )

    estoque_minimo = ler_inteiro(
        "Quantidade mínima para alerta: ",
        0
    )

    preco = ler_float(
        "Preço unitário: R$ ",
        0
    )

    # Cada produto é armazenado em um dicionário.
    produto = {
        "id": id_produto,
        "nome": nome,
        "categoria": categoria,
        "quantidade": quantidade,
        "estoque_minimo": estoque_minimo,
        "preco": preco
    }

    # Adiciona o produto ao dicionário principal.
    produtos[id_produto] = produto

    print("\nProduto cadastrado com sucesso!")

    # Se o estoque inicial já estiver baixo, o sistema avisa.
    if verificar_estoque_baixo(produto):
        print(" ATENÇÃO: Este produto já está com estoque baixo!")

    pausar()


# ------------------------------------------------------------
# EDIÇÃO DE PRODUTOS
# ------------------------------------------------------------

def editar_produto():
    """
    Permite alterar as informações de um produto já cadastrado.
    """

    print("\n" + "=" * 50)
    print("             EDITAR PRODUTO")
    print("=" * 50)

    if not produtos:
        print("Não existem produtos cadastrados.")
        pausar()
        return

    id_produto = ler_inteiro("Digite o ID do produto que deseja editar: ")

    if id_produto not in produtos:
        print("Produto não encontrado.")
        pausar()
        return

    produto = produtos[id_produto]

    print("\nProduto encontrado:")
    exibir_produto(produto)

    print("\nDigite os novos dados.")
    print("Pressione ENTER para manter a informação atual.")

    # Alteração do nome
    novo_nome = input(f"Nome [{produto['nome']}]: ").strip()

    if novo_nome:
        produto["nome"] = novo_nome

    # Alteração da categoria
    alterar_categoria = input(
        "Deseja alterar a categoria? (S/N): "
    ).strip().upper()

    if alterar_categoria == "S":
        produto["categoria"] = escolher_categoria()

    # Alteração do estoque mínimo
    while True:
        nova_minima = input(
            f"Estoque mínimo [{produto['estoque_minimo']}]: "
        ).strip()

        if nova_minima == "":
            break

        try:
            nova_minima = int(nova_minima)

            if nova_minima < 0:
                print("O estoque mínimo não pode ser negativo.")
            else:
                produto["estoque_minimo"] = nova_minima
                break

        except ValueError:
            print("Digite um número inteiro válido.")

    # Alteração do preço
    while True:
        novo_preco = input(
            f"Preço [{formatar_preco(produto['preco'])}]: R$ "
        ).strip()

        if novo_preco == "":
            break

        try:
            novo_preco = float(novo_preco.replace(",", "."))

            if novo_preco < 0:
                print("O preço não pode ser negativo.")
            else:
                produto["preco"] = novo_preco
                break

        except ValueError:
            print("Digite um preço válido.")

    print("\nProduto atualizado com sucesso!")

    pausar()


# ------------------------------------------------------------
# REMOÇÃO DE PRODUTOS
# ------------------------------------------------------------

def remover_produto():
    """
    Remove um produto do sistema.
    """

    print("\n" + "=" * 50)
    print("             REMOVER PRODUTO")
    print("=" * 50)

    if not produtos:
        print("Não existem produtos cadastrados.")
        pausar()
        return

    id_produto = ler_inteiro("Digite o ID do produto: ")

    if id_produto not in produtos:
        print("Produto não encontrado.")
        pausar()
        return

    produto = produtos[id_produto]

    print("\nProduto selecionado:")
    exibir_produto(produto)

    confirmacao = input(
        "\nTem certeza que deseja remover este produto? (S/N): "
    ).strip().upper()

    if confirmacao == "S":
        del produtos[id_produto]
        print("Produto removido com sucesso!")
    else:
        print("Operação cancelada.")

    pausar()


# ------------------------------------------------------------
# EXIBIÇÃO DE PRODUTO
# ------------------------------------------------------------

def exibir_produto(produto):
    """
    Exibe todas as informações de um produto.
    """

    print("-" * 50)
    print(f"ID:               {produto['id']}")
    print(f"Nome:             {produto['nome']}")
    print(f"Categoria:        {produto['categoria']}")
    print(f"Quantidade:       {produto['quantidade']}")
    print(f"Estoque mínimo:   {produto['estoque_minimo']}")
    print(f"Preço unitário:   {formatar_preco(produto['preco'])}")

    valor_total = produto["quantidade"] * produto["preco"]

    print(f"Valor em estoque: {formatar_preco(valor_total)}")

    if verificar_estoque_baixo(produto):
        print("Status:            ESTOQUE BAIXO")
    else:
        print("Status:             ESTOQUE NORMAL")

    print("-" * 50)


# ------------------------------------------------------------
# CONSULTA DE PRODUTOS
# ------------------------------------------------------------

def consultar_produto():
    """
    Permite buscar produtos por ID, nome ou categoria.
    """

    print("\n" + "=" * 50)
    print("            CONSULTAR PRODUTOS")
    print("=" * 50)

    if not produtos:
        print("Não existem produtos cadastrados.")
        pausar()
        return

    print("\n1 - Buscar por ID")
    print("2 - Buscar por nome")
    print("3 - Buscar por categoria")
    print("4 - Listar todos")

    opcao = ler_inteiro("Escolha uma opção: ")

    encontrados = []

    if opcao == 1:

        id_busca = ler_inteiro("Digite o ID: ")

        if id_busca in produtos:
            encontrados.append(produtos[id_busca])

    elif opcao == 2:

        nome_busca = ler_texto(
            "Digite o nome ou parte do nome: "
        ).lower()

        # Percorre todos os produtos procurando pelo nome.
        for produto in produtos.values():
            if nome_busca in produto["nome"].lower():
                encontrados.append(produto)

    elif opcao == 3:

        categoria_busca = escolher_categoria()

        for produto in produtos.values():
            if produto["categoria"] == categoria_busca:
                encontrados.append(produto)

    elif opcao == 4:

        encontrados = list(produtos.values())

    else:
        print("Opção inválida.")
        pausar()
        return

    # Exibe os resultados encontrados.
    if encontrados:
        print(f"\nProdutos encontrados: {len(encontrados)}")

        for produto in encontrados:
            exibir_produto(produto)

    else:
        print("\nNenhum produto encontrado.")

    pausar()


# ------------------------------------------------------------
# ENTRADA E SAÍDA DE ESTOQUE
# ------------------------------------------------------------

def movimentar_estoque():
    """
    Registra uma entrada ou saída de produtos.
    """

    print("\n" + "=" * 50)
    print("           MOVIMENTAÇÃO DE ESTOQUE")
    print("=" * 50)

    if not produtos:
        print("Não existem produtos cadastrados.")
        pausar()
        return

    id_produto = ler_inteiro("Digite o ID do produto: ")

    if id_produto not in produtos:
        print("Produto não encontrado.")
        pausar()
        return

    produto = produtos[id_produto]

    print(f"\nProduto: {produto['nome']}")
    print(f"Estoque atual: {produto['quantidade']} unidades")

    print("\n1 - Entrada de produtos")
    print("2 - Saída de produtos")

    opcao = ler_inteiro("Escolha uma opção: ")

    if opcao not in (1, 2):
        print("Opção inválida.")
        pausar()
        return

    quantidade = ler_inteiro(
        "Digite a quantidade movimentada: ",
        1
    )

    # Entrada de estoque
    if opcao == 1:

        produto["quantidade"] += quantidade

        tipo = "Entrada"

        print(
            f"\nEntrada de {quantidade} unidade(s) registrada!"
        )

    # Saída de estoque
    else:

        # Verifica se existe quantidade suficiente.
        if quantidade > produto["quantidade"]:
            print(
                "\n ERRO: Não há quantidade suficiente "
                "em estoque para realizar essa saída."
            )
            pausar()
            return

        produto["quantidade"] -= quantidade

        tipo = "Saída"

        print(
            f"\nSaída de {quantidade} unidade(s) registrada!"
        )

    # Registra a movimentação na lista de histórico.
    movimentacao = (
        tipo,
        produto["id"],
        produto["nome"],
        quantidade,
        produto["quantidade"]
    )

    historico.append(movimentacao)

    print(
        f"Novo estoque: {produto['quantidade']} unidade(s)"
    )

    # Verifica se o produto ficou abaixo do mínimo.
    if verificar_estoque_baixo(produto):
        print(
            "\nALERTA: O produto está com estoque baixo!"
        )

    pausar()


# ------------------------------------------------------------
# RELATÓRIO DE ESTOQUE
# ------------------------------------------------------------

def relatorio_estoque():
    """
    Exibe um relatório com todos os produtos cadastrados.
    """

    print("\n" + "=" * 70)
    print("                    RELATÓRIO DE ESTOQUE")
    print("=" * 70)

    if not produtos:
        print("Nenhum produto cadastrado.")
        pausar()
        return

    # Variável para calcular o valor geral do estoque.
    valor_total_estoque = 0

    print(
        f"{'ID':<6}"
        f"{'PRODUTO':<25}"
        f"{'CATEGORIA':<18}"
        f"{'QTD':<8}"
        f"{'PREÇO':<12}"
    )

    print("-" * 70)

    # Percorre os produtos utilizando um laço FOR.
    for produto in produtos.values():

        valor_total = (
            produto["quantidade"] *
            produto["preco"]
        )

        valor_total_estoque += valor_total

        print(
            f"{produto['id']:<6}"
            f"{produto['nome'][:23]:<25}"
            f"{produto['categoria'][:16]:<18}"
            f"{produto['quantidade']:<8}"
            f"{formatar_preco(produto['preco']):<12}"
        )

    print("-" * 70)

    print(
        f"Valor total do estoque: "
        f"{formatar_preco(valor_total_estoque)}"
    )

    print(f"Total de produtos cadastrados: {len(produtos)}")

    pausar()


# ------------------------------------------------------------
# RELATÓRIO DE ESTOQUE BAIXO
# ------------------------------------------------------------

def relatorio_baixo_estoque():
    """
    Exibe apenas os produtos que estão com estoque
    abaixo ou igual ao estoque mínimo.
    """

    print("\n" + "=" * 60)
    print("             RELATÓRIO DE ESTOQUE BAIXO")
    print("=" * 60)

    produtos_baixos = []

    # Verifica todos os produtos.
    for produto in produtos.values():

        if verificar_estoque_baixo(produto):
            produtos_baixos.append(produto)

    if not produtos_baixos:
        print("\n Nenhum produto está com estoque baixo.")
        pausar()
        return

    print(
        f"\n Foram encontrados "
        f"{len(produtos_baixos)} produto(s) com estoque baixo.\n"
    )

    for produto in produtos_baixos:

        print(f"ID: {produto['id']}")
        print(f"Produto: {produto['nome']}")
        print(f"Quantidade atual: {produto['quantidade']}")
        print(f"Quantidade mínima: {produto['estoque_minimo']}")

        print("-" * 40)

    pausar()


# ------------------------------------------------------------
# HISTÓRICO DE MOVIMENTAÇÕES
# ------------------------------------------------------------

def exibir_historico():
    """
    Exibe todas as entradas e saídas realizadas.
    """

    print("\n" + "=" * 70)
    print("                HISTÓRICO DE MOVIMENTAÇÕES")
    print("=" * 70)

    if not historico:
        print("Nenhuma movimentação foi registrada.")
        pausar()
        return

    # O histórico utiliza tuplas, demonstrando mais um
    # conceito solicitado na avaliação.
    for numero, movimento in enumerate(historico, start=1):

        tipo, id_produto, nome, quantidade, saldo = movimento

        print(f"\nMovimentação #{numero}")
        print(f"Tipo:       {tipo}")
        print(f"ID:         {id_produto}")
        print(f"Produto:    {nome}")
        print(f"Quantidade: {quantidade}")
        print(f"Saldo após: {saldo}")
        print("-" * 50)

    pausar()


# ------------------------------------------------------------
# ESTATÍSTICAS DO SISTEMA
# ------------------------------------------------------------

def mostrar_estatisticas():
    """
    Exibe algumas informações gerais sobre o estoque.
    Essa é uma funcionalidade extra adicionada para valorizar
    o projeto.
    """

    print("\n" + "=" * 60)
    print("                ESTATÍSTICAS DO ESTOQUE")
    print("=" * 60)

    total_produtos = len(produtos)

    quantidade_total = 0
    valor_total = 0
    produtos_baixos = 0

    # Calcula os dados percorrendo os produtos.
    for produto in produtos.values():

        quantidade_total += produto["quantidade"]

        valor_total += (
            produto["quantidade"] *
            produto["preco"]
        )

        if verificar_estoque_baixo(produto):
            produtos_baixos += 1

    print(f"Quantidade de produtos cadastrados: {total_produtos}")
    print(f"Quantidade total de itens: {quantidade_total}")
    print(f"Valor total do estoque: {formatar_preco(valor_total)}")
    print(f"Produtos com estoque baixo: {produtos_baixos}")
    print(f"Movimentações realizadas: {len(historico)}")

    pausar()


# ------------------------------------------------------------
# MENU PRINCIPAL
# ------------------------------------------------------------

def menu():
    """
    Exibe o menu principal e controla a navegação do sistema.
    """

    while True:

        print("\n")
        print("=" * 60)
        print("        SISTEMA DE GERENCIAMENTO DE ESTOQUE")
        print("=" * 60)

        print("\n1  - Cadastrar produto")
        print("2  - Editar produto")
        print("3  - Remover produto")
        print("4  - Consultar produto")
        print("5  - Entrada/Saída de estoque")
        print("6  - Relatório de estoque")
        print("7  - Relatório de estoque baixo")
        print("8  - Histórico de movimentações")
        print("9  - Estatísticas do sistema")
        print("0  - Sair")

        print("=" * 60)

        opcao = ler_inteiro("Escolha uma opção: ")

        # Estrutura de seleção para navegar pelo sistema.
        if opcao == 1:
            adicionar_produto()

        elif opcao == 2:
            editar_produto()

        elif opcao == 3:
            remover_produto()

        elif opcao == 4:
            consultar_produto()

        elif opcao == 5:
            movimentar_estoque()

        elif opcao == 6:
            relatorio_estoque()

        elif opcao == 7:
            relatorio_baixo_estoque()

        elif opcao == 8:
            exibir_historico()

        elif opcao == 9:
            mostrar_estatisticas()

        elif opcao == 0:
            print("\nObrigado por utilizar o sistema!")
            print("Programa encerrado.")
            break

        else:
            print("\nOpção inválida! Escolha uma opção do menu.")


# ------------------------------------------------------------
# INÍCIO DO PROGRAMA
# ------------------------------------------------------------

# Esta condição garante que o menu será executado quando
# o arquivo for executado diretamente.
if __name__ == "__main__":
    menu()
