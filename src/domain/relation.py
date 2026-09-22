
#TIPOS DE RELAÇÕES: contém, revela, relacionado, leva_para, depende_de, encontrado_em, causado_por
class Relation:
    def __init__(self, origem, destino, tipo_relacao):
        self.origem = origem
        self.destino = destino
        self.tipo = tipo_relacao