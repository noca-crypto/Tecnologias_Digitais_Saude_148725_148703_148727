import csv  # Importa o módulo que permite ler ficheiros CSV.
from pais import Pais  # Importa a classe Pais do ficheiro pais.py.
import os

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
        registos = 0

        try:
            with open(caminho, "r", encoding="utf-8", newline="") as ficheiro:
                leitor= csv.reader(ficheiro, delimiter=",")
        except FileNotFoundError:
            print("Ficheiro não encontrado")

    def listar_paises(self):
        paises=[]
        anterior=""
        ficheiro = open(self.pasta + "esperanca_vida.csv", "r", encoding="utf-8")
        ficheiro.readline()

        for i in ficheiro: #linha
            nome="" #nome começa no 0
            for n in i: #letra a letra até que chega à vírgula e faz break
                if n==",":
                    break #se vir a vírgula para
                nome=nome+n #construir o nome letra a letra do 0, até à vírgula

            if nome != "" and nome != anterior:
                paises.append(nome)
                anterior=nome
        
        ficheiro.close()

        for i in paises:
            print(i)
        return paises






           

