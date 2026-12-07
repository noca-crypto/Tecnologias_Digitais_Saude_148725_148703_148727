#RF5- criar meta saúde - pedir ao utilizador nome, indicador, relação e valor
# e guardar na lista criada anteriormente
#chamada self.lista_metas, está em meta.py
#RF6 - Listar a meta, mostrar todas as metas criadas

from meta import Meta
# Responsável por representar e gerir os dados de cada meta criada pelo utlizador
class Gestor:
    def __init__(self):
        self.lista_paises=[] #as listas de países 
        self.lista_metas=[]  #são as listas que depois serão mostradas

    def criar_meta(self):
       
        print("---Criação de uma meta de saúde---")

        nome=input("Nome/Código do país: ")
        while nome=="": #ciclo que não deixa não preencher
            print("Não pode estar vazio!")
            nome=input("Nome/Código: ")

        valido=True
        while valido:
            try:
                print("""
Escolha o indicador:
    1. Esperança de vida:
    2. Despesas
    3. Médicos """)
                
                opcao=int(input("Escolha um número de acordo com a opção que pretende aceder: "))
                if opcao==1:
                    indicador="Esperança de vida"
                    valido=False

                elif opcao==2:
                    indicador="Despesa"
                    valido=False

                elif opcao==3:
                    indicador="Médicos"
                    valido=False

                else:
                    print("Escolha uma opção válida!")
                    #como o ciclo repete não metemos valido=False aqui

            except ValueError:
                print("ERRO Insira um número válido!")

        #pedir o valor aqui, para ver a meta e comparar com os ccv- 
        #A relação entre o indicador e o valor objeivo
        #(maior, menor, igual, maior ou igual e menor ou igual)


        valido=True
        while valido:
            try:
                valor_objetivo=float(input("Insira o valor objetivo para a meta: "))
                if valor_objetivo<

                elif valor_objetivo>

                elif valor_objetivo=


                valido=False
            except ValueError:
                print("Insira um valor válido!")


