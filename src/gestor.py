#RF5- criar meta saúde - pedir ao utilizador nome, indicador, relação e valor
# e guardar na lista criada anteriormente
#chamar o self.lista_metas, está em meta.py
#RF6 - Listar a meta, mostrar todas as metas criadas
from meta import Meta
class Gestor:
    def __init__(self):
        self.lista_paises=[] #as listas de países 
        self.lista_metas=[]  #são as listas que depois serão mostradas

    def criar_meta(self):
       
        print("---Criação de uma meta de saúde---")
        print("nota: O nome do país serve como nome da meta")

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
                    continue
                    
            except ValueError:
                print("ERRO Insira um número válido!")
 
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
                    continue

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
            input("Precione enter para continuar")
            return #sai daqui e volta ao menu
        else:
            
                print("As metas são: ")
                for i in self.lista_metas:
                    print(i)

                remover=input("Que meta deseja remover? ")
                for i in self.lista_metas:
                    if i.get_nome()==remover:
                        self.lista_metas.remove(i)
                        print("Meta removida")
                        input("Precione enter para continuar")
                        return
                else:
                    print("A meta não existe!")
                    input("Precione enter para continuar")
                    return
                
    def editar_meta(self):
        tamanho=len(self.lista_metas)
        if tamanho==0:
            print("Erro, não há metas para editar")
            input("Precione enter para continuar ")
            return
        for i in self.lista_metas:
            print(i)

        mudar=input("Insira o nome da meta deseja editar: ")
        try:
            for i in self.lista_metas:
                if i.get_nome() == mudar :
                    novo_nome=input("Insira o novo nome: ")
                    i.set_nome(novo_nome)
                    novo_indicador=input("Insira o novo indicador: (Esperança de vida/ Despesas/ Médicos) ")
                    i.set_indicador(novo_indicador)
                    novo_valor=float(input("Insira o novo valor: "))
                    i.set_valor_objetivo(novo_valor)
                    nova_relacao=input("Insira a nova relação: ")
                    i.set_relacao(nova_relacao)
                    print("Meta atualizada")
                    print("Novos valores: ")
                    print(i.get_nome(), i.get_indicador(), i.get_valor_objetivo(), i.get_relacao())
                    return
        except ValueError:
            print("Insira um valor válido!")

        else:
            print("Erro meta não existe!")
            return

    def cumprir_meta(self):
        nome=input("Insira o nome da meta: ")
        valor=float(input("Insira o valor para comparar: "))

        for meta in self.lista_metas: #verifica as metas 1 a 1
            if meta.get_nome()==nome: #verifica se o nome está de acordo com o nome dado na variável aqui em cima
                objetivo= float(meta.get_valor_objetivo()) #busca o valor no getter da meta e torna-o e decimal
                relacao = meta.get_relacao() #busca a relação chamando pelo seu nome e atribuir lhe variável

                if relacao == "maior":
                    cumprida = valor > objetivo
                    

                elif relacao == "menor":
                    cumprida = valor < objetivo
                    

                elif relacao == "menor ou igual":
                    cumprida = valor <= objetivo
                    

                elif relacao == "maior ou igual":
                    cumprida = valor >= objetivo
                    

                elif relacao =="igual":
                    cumprida = valor == objetivo
                    
                else:
                    print("Relação inválida!")
                    input("Precione enter para continuar ")
                    return
                if cumprida:
                    print("Meta cumprida")
                else:
                    print("Meta não cumprida")
                    input("Precione enter para continuar ")
                    return
