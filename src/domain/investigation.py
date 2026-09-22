from domain.proficiency import Proficiency

class Investigation:
    def __init__(self, tipo="Geral", descricao=""):
        self.descricao = descricao 
        self.tipo = tipo 
        self.testes = []

    def adicionar_teste(self, pericia, dt, sucesso, falha):
        teste = Proficiency(
            pericia,
            dt,
            sucesso,
            falha
        )
        self.testes.append(teste)

    def remover_teste(self, pericia, dt):
        for teste in self.testes:
            if teste.pericia == pericia and teste.dt == dt:
                self.testes.remove(teste)
                return  