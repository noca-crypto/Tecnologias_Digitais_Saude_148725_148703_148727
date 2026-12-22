import csv

class GestorDados:
    def __init__(self, pasta="data/"):
        self.pasta = pasta

    def listar_paises(self):
        paises = []
        caminho = self.pasta + "esperanca_vida.csv"

        try:
            with open(caminho, "r", encoding="utf-8") as ficheiro:
                leitor_csv = csv.reader(ficheiro)
                next(leitor_csv)  # ignora o cabeçalho

                for linha in leitor_csv:
                    if linha:
                        pais = linha[0]
                        if pais not in paises:
                            paises.append(pais)
        except OSError:
            print("Ficheiro não encontrado.")
            return paises

        for pais in paises:
            print(pais)

        return paises