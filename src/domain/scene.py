from domain.tags import Tags

class Scene:
    def __init__(self, titulo):
        self.titulo = titulo
        self.elementos = []
        self.containers = []
        self.relacao = []

    def adicionar_elemento(self, elemento):
        self.elementos.append(elemento)

    def remover_elemento(self, elemento):
        self.elementos.remove(elemento)

    def adicionar_container(self, container):
        self.containers.append(container)

    def remover_container(self, container):
        self.containers.remove(container)

    def adicionar_relacao(self, relacao):
        self.relacao.append(relacao)

    def remover_relacao(self, relacao):
        self.relacao.remove(relacao)

    def filtrar_tag_cena(self, tag_busca):
        resultados = []

        #Aceita "secreto" ou Tags("secreto")
        buscar_tag = str(tag_busca.nome if isinstance(tag_busca, Tags) else tag_busca).lower()

        def busca_container(cont):
            for elem in cont.elementos:
                #Busca nos elementos do container, os elementos que tem aquela tag
                tags_elemento = []
                for tag in elem.tags:
                    tags_elemento.append(tag.nome.lower())
                if buscar_tag in tags_elemento and elem not in resultados:
                    resultados.append(elem)

            #Chamada recursiva da busca nos containers
            for sub_cont in cont.container:
                busca_container(sub_cont)

        #Busca nos elementos da cena
        for elem in self.elementos:
            tags_elemento = []
            for t in elem.tags:
                tags_elemento.append(t.nome.lower())
            if buscar_tag in tags_elemento and elem not in resultados:
                resultados.append(elem)

        #chamada nos containers da cena
        for cont in self.container:
            busca_container(cont)

        return resultados