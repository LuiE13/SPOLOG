def exibir_menu():
    """
    Exibe as opçãos disponíveis no sistema.
    """
    print("\n" + "=" * 55)
    print("SISTEMA DE BIBLIOTECA")
    print("=" * 55)
    print("1 - Cadastrar livro")
    print("2 - Exportar cadastro de livros")
    print("3 - Cadastrar usuário")
    print("4 - Realizar empréstimo")
    print("5 - Exportar cadastro de empréstimos")
    print("6 - Listar livros cadastrados")
    print("0 - Encerrar o programa")
    print("=" * 55)


def ler_opcao():
    """
    Lê e valida a opção informada pelo usuario.
    """
    opcoes_validas = {"0", "1", "2", "3", "4", "5", "6"}

    while True:
        opcao = input("Escolha uma opção: ").strip()

        if opcao in opcoes_validas:
            return opcao

        print("Opção invalida. Escolha uma opção entre 0 e 6.")


def pausar():
    """
    Interrompe temporariamente a execução até que
    o usuario pressione Enter.
    """
    input("\nPressione Enter para continuar...")
