

# A ideia é que os elementos sejam dos tipos DESCRICAO, LOCAL, OBJETO, NPC, PISTA, ITEM, EVENTO
class Element:
    def __init__(self, nome, tipo, descricao=""):
        self.nome = nome
        self.tipo = tipo
        self.descricao = descricao
        self.investigacao = None #pode ativar ou desativar a investigação deste objeto
        self.tags = []

    def __str__(self):
        return "self.nome"
    
    def associar_investigacao(self, investigacao):
        self.investigacao = investigacao

    def remover_investigacao(self):
        self.investigacao = None

    def adicionar_tag(self, tag):
        if tag not in self.tags:
            self.tags.append(tag)

    def remover_tag(self, tag):
        if tag in self.tags:
            self.tags.remove(tag)