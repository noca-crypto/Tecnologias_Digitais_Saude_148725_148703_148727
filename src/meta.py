class Meta:
    def __init__(self, nome, indicador, valor_objetivo, relacao):
        self.nome=nome
        self.indicador=indicador
        self.valor_objetivo=valor_objetivo
        self.relacao=relacao

        #setters e getters para encapsulamento
    def get_nome(self):
        return self.nome
    def get_indicador(self):
        return self.indicador
    def get_valor_objetivo(self):
        return self.valor_objetivo
    def get_relacao(self):
        return self.relacao

    def set_nome(self, nome): #setters- alteram os atributos para garantir que são válidos
        if nome !="": #verifica se existe algo escrito ou não
            self.nome=nome
        else:
            print("O nome não pode estar vazio")

    def set_indicador(self, indicador):
        indicadores_validos=["Esperança de vida", "Despesas", "Médicos"] #os indicadores do enunciado
        if indicador in indicadores_validos: #vê se pertence à lista dos indicadores
            self.indicador=indicador
        else:
            print("Indicador inválido!") #se não estiver, é inválido


    def set_valor_objetivo(self, valor_objetivo):
        try:
            self.valor_objetivo=float(valor_objetivo) #para ser número décimal e der erro se não for número
        except ValueError:
            print("Insere um valor válido")


    def set_relacao(self, relacao):
        relacoes=["maior", "menor", "igual", "maior ou igual", "menor ou igual"]

        if relacao in relacoes:
            self.relacao=relacao
        else:
            print("Relação inválida!")

    def __str__(self):

        return f"""
Meta: {self.nome}
Indicador: {self.indicador}
Condição: {self.relacao} {self.valor_objetivo} """
    