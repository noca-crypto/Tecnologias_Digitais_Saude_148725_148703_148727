import csv  # Importa o módulo que permite ler ficheiros CSV.
from pais import Pais  # Importa a classe Pais do ficheiro pais.py.

class GestorDados:

    # Construtor: inicializa o caminho da pasta dos datasets.
    def __init__(self, pasta="data/"):
        self.pasta = pasta  # Guarda o caminho da pasta onde estão os ficheiros CSV.

    # Getter: permite consultar o caminho da pasta.
    def get_pasta(self):
        return self.pasta

    # Setter: permite alterar o caminho da pasta.
    def set_pasta(self, pasta):
        self.pasta = pasta

    # Define a representação textual do objeto GestorDados.
    def __str__(self):
        return f"GestorDados (pasta: {self.pasta})"  # Apresenta o caminho da pasta.
    
    def ler_ficheiro(self, nome_ficheiro, indicador, paises):

        caminho = self.pasta + nome_ficheiro
        
        try:
            with open(caminho, "r", encoding="utf-8") as ficheiro:
                leitor_csv= csv.reader(ficheiro)
                next(leitor_csv)

                for i in leitor_csv:
                    nome=i[0] #coluna 0
                    codigo=i[1]
                    ano= int(i[2])
                    valor=float(i[3])

                    pais_procurar=""
                    for n in paises:
                        if n.get_nome()==nome:
                            pais_procurar=n
                            
                    if pais_procurar=="":
                        pais_procurar=Pais(nome, codigo)
                        paises.append(pais_procurar)
                    pais_procurar.adicionar_valor(indicador, ano, valor)

        except FileNotFoundError:
            print("Ficheiro não encontrado")

    def carregar_datasets(self, paises):
        self.ler_ficheiro("esperanca_vida.csv", "esperanca_vida", paises)
        self.ler_ficheiro("despesa_saude.csv", "despesa", paises)
        self.ler_ficheiro("medicos.csv", "medicos", paises)



    def listar_paises(self):
        paises = []
        caminho = self.pasta + "esperanca_vida.csv"

        try:
            with open(caminho, "r", encoding="utf-8") as ficheiro:
                leitor_csv = csv.reader(ficheiro)
                next(leitor_csv)  # ignora o cabeçalho

                for i in leitor_csv:
                    if i:
                        pais = i[0]
                        if pais not in paises:
                            paises.append(pais)

        except OSError:
            print("Ficheiro não encontrado.")
            return paises
        
        paises.sort() #ordem alfabetica

        for pais in paises:
            print(pais)

        return paises

           

