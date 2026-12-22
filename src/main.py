#aqui é o menu do programa
from gestor import Gestor
from gestorDados import GestorDados


def main():
    gestor=Gestor() #os elifs só funcionam se chamar o gestor primeiro
    gestor_dados=GestorDados("data/")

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

            if escolha==1: #carregar datasets
                gestor_dados.carregar_datasets(gestor.lista_paises)
                print("Países carregados:", len(gestor.lista_paises))

            elif escolha==2: #listar países
                gestor_dados.listar_paises()
                
            elif escolha==3: #consultar indicadores de um país
                gestor.consultar_indicadores()

            elif escolha==4: #comparar indicadores
                gestor.comparar_paises()

            elif escolha==5: #criar meta de saúde
                gestor.criar_meta()

            elif escolha==6: #listar as metas
                gestor.listar_metas()

            elif escolha==7: #editar meta
                gestor.editar_meta()

            elif escolha==8: #apagar meta
                gestor.apagar_meta()

            elif escolha==9: #vizualizar paises que cumprem a meta
                print("""
1. Países num ano
2. Anos de um pais""")
                escolha=int(input("Escola uma opção: "))
                if escolha==1:
                    gestor.cumprir_meta()
                elif escolha==2:
                    gestor.anos_cumprem_meta()
                else:
                    print("Opção inválida")

            elif escolha ==10: #sair
                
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

main()



