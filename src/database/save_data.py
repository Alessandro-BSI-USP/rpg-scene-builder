from database.connection import get_connection
from domain.scene import Scene
from domain.element import Element
from domain.container import Container


class SaveScene:
    def __init__(self):
        self.save_container = SaveContainer()
  
    def salvar_cena(self, cena: Scene) -> int:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO scenes (titulo) VALUES (?)",
                (cena.titulo,)
            )
            cena_id = cursor.lastrowid

            for elemento in cena.elementos:
                cursor.execute(
                    "INSERT INTO elements (nome, tipo, descricao, scene_id) VALUES (?, ?, ?, ?)",
                    (elemento.nome, elemento.tipo, elemento.descricao, cena_id)
                )
            conn.commit()

        for cont in cena.containers:
            self.save_container.salvar_container(id_cena=cena_id, container=cont)

        return cena_id

    def carregar_cena_id(self, id_cena: int) -> Scene:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute("SELECT titulo FROM scenes WHERE id = ?", (id_cena,))
            cena_row = cursor.fetchone()

            if not cena_row:
                return None

            nova_cena = Scene(titulo=cena_row[0])

            cursor.execute("SELECT nome, tipo, descricao FROM elements WHERE scene_id = ?", (id_cena,))
            elementos_rows = cursor.fetchall()

            for elem_row in elementos_rows:
                novo_elemento = Element(nome=elem_row[0], tipo=elem_row[1], descricao=elem_row[2])
                nova_cena.adicionar_elemento(novo_elemento)

            cursor.execute(
                "SELECT id FROM containers WHERE scene_id = ? AND parent_container_id IS NULL", 
                (id_cena,)
            )
            container_ids = cursor.fetchall()

        #Reconstruir containes da cena
        for cont_row in container_ids:
            cont_id = cont_row[0]
            container_objeto = self.save_container.carregar_container(cont_id)
            if container_objeto:
                nova_cena.adicionar_container(container_objeto)

        return nova_cena

class SaveContainer:
    def salvar_container(self, id_cena: int, container: Container, id_parent_container: int = None ) -> Container:
        with get_connection() as conn:
            cursor = conn.cursor()
            
            # Salvar o container
            cursor.execute(
                "INSERT INTO containers (nome, descricao, scene_id, parent_container_id) VALUES (?, ?, ?, ?)",
                (container.nome, container.descricao, id_cena, id_parent_container)
            )
            container_id = cursor.lastrowid

            #Salva os elementos do container
            for elemento in container.elementos:
                cursor.execute(
                    "INSERT INTO elements (nome, tipo, descricao, container_id) VALUES (?, ?, ?, ?)",
                    (elemento.nome, elemento.tipo, elemento.descricao, container_id)
                )
            conn.commit()

            #Função recursiva para salvar os subcontainers
            for subcontainer in container.container:
                self.salvar_container(id_cena, subcontainer, id_parent_container=container_id)

            return container_id

    def carregar_container (self, id_container: int) -> Container:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                "SELECT nome, descricao FROM containers WHERE id = ?",
                (id_container,)
            )
            container_row = cursor.fetchone()

            if not container_row:
                return None

            novo_container = Container(container_row[0], container_row[1])   

            #Recuperar os elementos do container
            cursor.execute(
                "SELECT nome, tipo, descricao FROM elements WHERE container_id = ?", 
                (id_container,)
            )
            elementos_rows = cursor.fetchall()

            for elem_row in elementos_rows:
                novo_elemento = Element(nome=elem_row[0], tipo=elem_row[1], descricao=elem_row[2])
                novo_container.adicionar_elemento(novo_elemento)

            #Recuperar subcontainers
            cursor.execute(
                "SELECT id FROM containers WHERE parent_container_id = ?",
                (id_container,)
            )
            sub_ids = cursor.fetchall()

        # faz a busca nos subcontainers
        for sub_row in sub_ids:
            sub_id = sub_row[0]

            novo_sub_container = self.carregar_container(sub_id)

            if novo_sub_container:
                novo_container.adicionar_container(novo_sub_container)

        return novo_container


class SaveElement:
    def salvar_elemento(self, elemento: Element, id_cena: int = None, id_container: int = None) -> int:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO elements (nome, tipo, descricao, scene_id, container_id) VALUES (?, ?, ? ,? , ?)",
                (elemento.nome, elemento.tipo, elemento.descricao, id_cena, id_container)
            )     

            novo_elemento = cursor.lastrowid
            conn.commit()
            return novo_elemento
        
print("Dados Salvos")