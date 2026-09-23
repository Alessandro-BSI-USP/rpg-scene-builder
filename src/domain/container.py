

class Container:
    def __init__(self, nome, descricao=""):
        self.nome = nome
        self.descricao = descricao
        self.elementos = []
        self.container = []

    def __str__(self):
        return "self.nome"
    
    def adicionar_elemento(self, elemento):
        self.elementos.append(elemento)

    def remover_elemento(self, elemento):
        self.elementos.remove(elemento)

    def adicionar_container(self, container):
        self.container.append(container)
    
    def remover_container(self, container):
        self.container.remove(container)

    #Futuramente colocar busca nos containers filhos de um container