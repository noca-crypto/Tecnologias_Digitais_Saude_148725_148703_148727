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
                print(""" 
Escolha a relação entre o indicador e o objetivo:
1. Maior
2. Menor
3. Igual
4. Maior ou igual
5. Menor ou igual""")
                opcao=int(input("Insira o valor objetivo para a meta: "))
                if opcao==1:
                    relacao="maior"

                elif opcao==2:
                    relacao="menor"

                elif opcao==3:
                    relacao="igual"

                elif opcao==4:
                    relacao="maior ou igual"
                    

                elif opcao==5:
                    relacao="menor ou igual"
                    
                else:
                    print("Escolha uma opção válida")

                valor_objetivo=float(input("Insira o valor do objetivo: "))
                if valor_objetivo<=0:
                    print("Não pode ser negativo nem 0")
                else:
                    valido=False

            except ValueError:
                print("Insira um valor válido!")

#criar a meta
        nova_meta=Meta(nome, indicador, valor_objetivo, relacao)
        self.lista_metas.append(nova_meta)
        print("Meta criada")
        espaco=input("Precione enter para continuar")


    def apagar_meta (self):
        verificar=len(self.lista_metas)
        if verificar==0:
            print("Não há nenhuma meta")
        else:
            print("As metas são: ")
            print(self.lista_metas)
            remover=input("Que meta deseja remover? ")
            if remover in self.lista_metas:
                self.lista_metas.remove(remover)
            else:
                print("A meta não existe!")
