

class Scene:
    def __init__(self, titulo):
        self.titulo = titulo
        self.elementos = []
        self.container = []
        self.relacao = []

    def adicionar_elemento(self, elemento):
        self.elementos.append(elemento)

    def remover_elemento(self, elemento):
        self.elementos.remove(elemento)

    def adicionar_container(self, container):
        self.container.append(container)

    def remover_container(self, container):
        self.container.remove(container)

    def adicionar_relacao(self, relacao):
        self.relacao.append(relacao)

    def remover_relacao(self, relacao):
        self.relacao.remove(relacao)

    
