class Pais:

    # Construtor: inicializa os atributos de cada objeto da classe Pais.
    def __init__(self, nome, codigo):
        self.nome = nome              # nome do país (ex.: "Portugal").
        self.codigo = codigo          # código do país (ex.: "PRT").
        self.esperanca_vida = {}       # Dicionário vazio que associa cada ano ao valor da esperança de vida.
        self.despesa = {}              # Dicionário vazio que associa cada ano ao valor da despesa em saúde per capita.
        self.medicos = {}              # Dicionário vazio que associa cada ano ao número de médicos por 1000 habitantes.


    # ----- getters (ler os atributos) -----

    def get_nome(self):
        return self.nome  # devolve o nome do país.

    def get_codigo(self):
        return self.codigo  # devolve o código do país.

    def get_esperanca_vida(self):
        return self.esperanca_vida  # devolve o dicionário da esperança de vida.

    def get_despesa(self):
        return self.despesa  # devolve o dicionário da despesa em saúde.

    def get_medicos(self):
        return self.medicos  # devolve o dicionário dos valores dos médicos.

    # ----- setters (alterar os atributos) -----

    def set_nome(self, nome):
        self.nome = nome  # substitui o nome atual pelo novo nome.

    def set_codigo(self, codigo):
        self.codigo = codigo  # substitui o código atual pelo novo código.

    def set_esperanca_vida(self, valores):
        self.esperanca_vida = valores  # substitui o dicionário da esperança de vida.

    def set_despesa(self, valores):
        self.despesa = valores  # substitui o dicionário da despesa em saúde.

    def set_medicos(self, valores):
        self.medicos = valores  # substitui o dicionário dos valores dos médicos.

    # ----- guardar o valor de um ano -----

    def adicionar_valor(self, indicador, ano, valor):
        # Recebe o identificador do indicador, o ano e o respetivo valor.
        # Utiliza o ano como chave do dicionário.

        if indicador == "esperanca_vida":  # Identificador da esperança de vida.
            self.esperanca_vida[ano] = valor  # guarda o valor no ano correspondente.

        elif indicador == "despesa":  # Identificador da despesa em saúde.
            self.despesa[ano] = valor  # guarda a despesa no ano correspondente.

        elif indicador == "medicos":  # Identificador dos médicos por 1000 habitantes.
            self.medicos[ano] = valor  # guarda o valor no ano correspondente.

    # ----- procurar o valor de um ano -----

    def get_valor(self, indicador, ano):
        # Procura o valor do indicador no dicionário correspondente.
        # O método get() devolve None caso o ano não exista.

        if indicador == "esperanca_vida":
            return self.esperanca_vida.get(ano)  

        elif indicador == "despesa":
            return self.despesa.get(ano)  

        elif indicador == "medicos":
            return self.medicos.get(ano)  

        return None  # Devolve None caso o indicador não seja reconhecido.

    # ----- texto que aparece quando se faz print(pais) -----

    def __str__(self):
        # A f-string permite inserir o nome e o código do país no texto.
        return f"{self.nome} ({self.codigo})"  # ex.: Portugal (PRT).
