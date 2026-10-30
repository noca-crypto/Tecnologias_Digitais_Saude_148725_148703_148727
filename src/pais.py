#aqui vai estar o nome do país e o seu código
#esperança média de vida
#despeza em saúde
#médicos por 1000 habitantes
class Pais:
    def __init__(self, nome, codigo):
        self.nome = nome                  # Nome do país (ex: "Portugal")
        self.codigo = codigo              # Código ou sigla (ex: "PRT")
        self.indicadores = {}             # Dicionário para guardar os dados (ex: ano como chave e indicadores como valores)

    def __str__(self):
        # Isto define como o país aparece quando fizermos print dele
        return f"{self.nome} ({self.codigo})"

    def adicionar_indicador(self, ano, dados):
        """Adiciona ou atualiza os indicadores de saúde para um determinado ano."""
        self.indicadores[ano] = dados

    def obter_indicador(self, ano):
        """Devolve os indicadores de um ano específico, se existirem."""
        return self.indicadores.get(ano, None)