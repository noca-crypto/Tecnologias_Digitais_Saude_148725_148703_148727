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
        print("nota: O nome do país serve como nome da meta, ou pode usar outro nome (Ex: M1)")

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
    2. Despesa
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
                opcao=int(input("Insira o número correspondente para a meta: "))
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
                        print("A lista agora é:")
                        self.listar_metas()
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
                    novo_indicador=input("Insira o novo indicador: (Esperança de vida/ Despesa/ Médicos) ")
                    i.set_indicador(novo_indicador)
                    novo_valor=float(input("Insira o novo valor: "))
                    i.set_valor_objetivo(novo_valor)
                    nova_relacao=input("Insira a nova relação: ")
                    i.set_relacao(nova_relacao)
                    print("Meta atualizada")
                    print("Novos valores: ")
                    print(i.get_nome(), i.get_indicador(), i.get_valor_objetivo(), i.get_relacao())
                    return
                
            print("Erro meta não existe") #está fora do for porque após verificar tudo é que dá erro.
            return
                
        except ValueError:
            print("Insira um valor válido!")

        

    def cumprir_meta(self):
        nome=input("Insira o nome da meta: ")
        ano=int(input("Insira o ano para comparar: "))
        if len(self.lista_metas)==0:
            print("Não há nenhuma meta na lista")
            input("precione enter para continuar ")
            return

        for meta in self.lista_metas: #verifica as metas 1 a 1
            if meta.get_nome()==nome: #verifica se o nome está de acordo com o nome dado na variável aqui em cima
                objetivo= float(meta.get_valor_objetivo()) #busca o valor no getter da meta e torna-o e decimal
                relacao = meta.get_relacao() #busca a relação chamando pelo seu nome e atribuir lhe variável


                #fazer a tradução, se a meta diz isto, procuro por isto:
                if meta.get_indicador()=="Esperança de vida":
                   chave ="esperanca_vida"
                elif meta.get_indicador() == "Despesa":
                    chave="despesa"
                else:
                    chave="medicos"

                for pais in self.lista_paises:
                    valor= pais.get_valor(chave, ano)

                    if valor != None: #há paises sem valores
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
                            print(pais, valor)
                        
                input("Precione enter para continuar ")
                return
            
    def anos_cumprem_meta(self):
        nome=input("Insira o nome da meta: ")
        nome_pais=input("Insira o nome do país: ")
        if len(self.lista_metas)==0:
            print("Não há nenhuma meta na lista.")
            input("Precione enter para continuar ")
            return


        for i in self.lista_metas:
            if i.get_nome()==nome:
                objetivo=i.get_valor_objetivo()
                relacao= i.get_relacao()

                if i.get_indicador()=="Esperança de vida":
                    chave ="esperanca_vida"
                elif i.get_indicador() == "Despesa":
                    chave="despesa"
                else:
                    chave="medicos"

                for n in self.lista_paises:
                    if n.get_nome() == nome_pais:
                        for ano in range (1900, 2025):
                            valor = n.get_valor(chave, ano)

                            if valor != None:
                                if relacao == "maior":
                                    cumprida = valor > objetivo
                                elif relacao == "menor":
                                    cumprida = valor < objetivo
                                elif relacao == "menor ou igual":
                                    cumprida = valor <= objetivo
                                elif relacao == "maior ou igual":
                                    cumprida = valor >= objetivo
                                else:
                                    cumprida = valor == objetivo

                                if cumprida:
                                    print(ano, valor)

                input("Precione enter para continuar ")
                return

        print("A meta não existe!")
                
    def listar_metas(self):
        if len(self.lista_metas)==0:
            print("Não há nenhuma meta para listar")
        else:
            for i in self.lista_metas:
                print(i)

    def consultar_indicadores(self): #méodo para consultar os indicadores de um país
        print(" Consulta de indicadores ")
        nome = input("Introduza o nome do país: ") 
        #estamos a criar um método que pede ao utilizador o nome do país para consultar os indicadores

        encontrado = None
        for pais in self.lista_paises:  #percorre os países da lista um a um
            if pais.get_nome().lower() == nome.lower(): #transforma as letras em minúsculas para conseguir comparar os dois sem distinguir maiúsculas de minúsculas 
                encontrado = pais #guarda o país encontrado na variável encontrado
                break
        if encontrado is None:
            print("País não encontrado!")
            return
        #se não encontrou o país, imprime a mensagem e sai da função

        ano = int(input("Introduza o ano: ")) #transforma aquilo que o utilizador introduz em um número inteiro
        esperanca = encontrado.get_valor("esperanca_vida", ano)
        despesa = encontrado.get_valor("despesa", ano)
        medicos = encontrado.get_valor("medicos", ano)
         #estamos a ir buscar às listas os valores dos indicadores do país encontrado para o ano introduzido
            
        nome_pais = encontrado.get_nome()

        print("\n  Resultados da consulta de indicadores para o país" )

        print("O país selecionado foi:", nome_pais)
        print("O ano selecionado foi:", ano)

        print("A esperança de vida é:", esperanca)
        print("A despesa em saúde é:", despesa)
        print("O número de médicos por 1000 habitantes é:", medicos)
        #apresenta os resultados da consulta de indicadores para o país selecionado e o ano selecionado, mostrando a esperança de vida, a despesa em saúde e o número de médicos por 1000 habitantes.
    
    def comparar_paises(self): #método para comparar os indicadores de dois países
        print("\n Comparação de indicadores entre países ")
        nome1 = input("Introduza o primeiro país: ")
        nome2 = input("Introduza o segundo país: ")

        pais1 = None
        pais2 = None
        for pais in self.lista_paises: #percorre os países da lista um a um
            if pais.get_nome().lower() == nome1.lower():  #transforma as letras em minúsculas para conseguir comparar os dois sem distinguir maiúsculas de minúsculas 
                pais1 = pais
            elif pais.get_nome().lower() == nome2.lower():
                pais2 = pais

        if pais1 is None:  #verifica se o país1 foi encontrado, se não foi encontrado imprime a mensagem e sai da função
            print("O primeiro país não foi encontrado!")
            return
        if pais2 is None:
            print("O segundo país não foi encontrado!")
            return
        ano = int(input("Introduza o ano que pretende comparar: ")) #pergunta ao utilizador o ano que pretende comparar os indicadores dos dois países
        esperanca1 = pais1.get_valor("esperanca_vida", ano)
        despesa1 = pais1.get_valor("despesa", ano)
        medicos1 = pais1.get_valor("medicos", ano)  #estamos a ir buscar às listas os valores dos indicadores do país 1 para o ano introduzido

        esperanca2 = pais2.get_valor("esperanca_vida", ano)
        despesa2 = pais2.get_valor("despesa", ano)
        medicos2 = pais2.get_valor("medicos", ano)  #estamos a ir buscar às listas os valores dos indicadores do país 2 para o ano introduzido
               
        print("\n Resultados da comparação de indicadores entre países ")
        print("Ano:", ano)

        print("\nPrimeiro país:", pais1.get_nome())
        print("Esperança de vida:", esperanca1)
        print("Despesa em saúde:", despesa1)
        print("Médicos por 1000 habitantes:", medicos1)

        print("\nSegundo país:", pais2.get_nome())
        print("Esperança de vida:", esperanca2)
        print("Despesa em saúde:", despesa2)
        print("Médicos por 1000 habitantes:", medicos2) # apresenta separadamente, para uma melhor visualização dos resultados da comparação de indicadores entre os dois países