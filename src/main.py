#aqui é o menu do programa
def mostrar_menu():

    valido= True

    titulo="Plataforma de Monotorização de Indicadores de Saúde"
    tracos=len(titulo)+4 #aqui temos um espaçamento para o título, para ficar mais bonito, tamanho do título +4

    numeros_das_opçoes=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    texto_opcoes=["Carregar datasets", "Listar países", "Consultar indicadores de um país/ano", 
                "Comparar indicadores entre países", "Criar meta de saúde", "Listar metas", "Editar meta",
                "Apagar meta", "Visualizar países que cumprem uma meta selecionada", "Sair"]

    while valido:

        try:

            print("-" * tracos) #o * serve para repetir os --- a quantidade de vezes que está imposta na variável tracos acima
            print(f"  {titulo}  ")  #nestas linhas, é mostrado o título seperado por traços em cima e em baixo
            print("-" * tracos)

            for i in range(len(numeros_das_opçoes)): #ou seja o que isto faz é o range do número das opções, que são 10, como começa em 0 são 9 logo o for repete as 10 vezes
                #e depois o print mostra essas opcoes ao lado do texto
                
                print(f"{numeros_das_opçoes[i]}. {texto_opcoes[i]}") #o i representa o número da posição, acima mencionado no range

            print("-" * tracos) #separador
            escolha=int(input("Escolha uma opção: "))

            if 1<=escolha<=9:
                print("Opção em desenvolvimento!")
                input("Pressiona ENTER para regressar ao menu:") #input sem nada espera até que o utilizador clique em enter para retornar à ação que neste caso volta ao inicio do ciclo
            elif escolha==10:
                valido=False
            else:
                print("Opção não existe!")
                print("Pressiona ENTER para regressar ao menu:")
                input()
                

        except ValueError:
            #se for escolhida uma opção que não existe dá erro por exceção
            print("---Essa opção não existe!---")
            input("Precione enter para continuar")
            input()

    fim_do_programa="Fim do programa"

    print("-" * tracos)
    print(f" {fim_do_programa} ") #fim do programa mais centrado com a variável espaços acima.
    print("-" * tracos)

    return

mostrar_menu()

