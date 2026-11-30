from crud.criar_banco import criar_banco

def menu():
    print('\n' + "=" * 30)
    print('   SISTEMA DE CADASTRO')
    print('\n' + "=" * 30)
    print('1 - Cadatrar pessoa')
    print('2 - Listar pessoas')
    print('3 - Excluir pessoa')
    print('4 - Buscar pessoa')
    print('0 - Sair')
    print( "=" * 30)


def main():

    if not criar_banco():
        print('Algum problema aconteceu ao criar o banco!')
        raise SystemExit


    while True:
        menu()
        choice = input('Escolha uma opção: ')

        match choice:
            case '1':
                if not cadastrar_pessoa():
                    print('\n[ERRO] Não foi possivel cadastrar a pessoa.')

            case '2':
                if not listar_pessoa():
                    print('\n[ERRO] Não foi possivel mostrar a listagem.')

            case '3':
                if not atualizar_pessoa():
                     print('\n[ERRO] Não foi possivel atualizar cadastro')

            case '4':
                if not excluir_pessoa():
                    print('\n[ERRO] Não foi possivel excluir a pessoa.')

            case '5':
                if not buscar_pessoa_por_nome():
                    print('\n[ERRO] Não foi possivel buscar dados.')

            case '0':
                print('\nEncerrando o sistem...')
                break      

            case _:
                print('[ERRO] Opção inválida! Escolha um valor entre 0 e 5.')
        input('Presione ENTER para continuar...')                               


if __name__ == '__main__':
    main()