#RF5- criar meta saúde
#RF6 - Listar a meta
from meta import Meta

class Gestor:
    def __init__(self):
        self.lista_paises=[]
        self.lista_metas=[] 


    def criar_meta(self):
       

        print("Criação de uma meta de saúde")


        nome=input("Nome/Código: ")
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


                elif opcao==2:


                elif opcao==3:

                else:
                    print("Escolha uma opção válida!")
                    
            except ValueError:
                print("ERRO Insira um número válido!")
