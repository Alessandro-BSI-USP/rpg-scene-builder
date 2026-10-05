from database.connection import get_connection
from domain.scene import Scene
from domain.element import Element
from domain.container import Container
from domain.investigation import Investigation


class SaveScene:
    def __init__(self):
        self.save_container = SaveContainer()
        self.save_investigation = SaveInvestigation()
        self.save_tag = SaveTag()
        self.save_relation = SaveRelation()

    def salvar_cena(self, cena: Scene) -> int:
        lista_elementos = []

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
                elem_id = cursor.lastrowid
                lista_elementos.append((elem_id, elemento))
                
            conn.commit()
        
        for elem_id, elemento in lista_elementos:
            if elemento.investigacao:
                self.save_investigation.salvar_investigacao(elem_id, elemento.investigacao)
            if elemento.tags:
                self.save_tag.salvar_tags(elem_id, elemento.tags)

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

            cursor.execute("SELECT id, nome, tipo, descricao FROM elements WHERE scene_id = ?", (id_cena,))
            elementos_rows = cursor.fetchall()

            for elem_id, nome, tipo, desc in elementos_rows:
                novo_elemento = Element(nome=nome, tipo=tipo, descricao=desc)
                novo_elemento.investigacao = self.save_investigation.carregar_investigacao(elem_id)
                novo_elemento.tags = self.save_tag.carregar_tags(elem_id)
                nova_cena.adicionar_elemento(novo_elemento)

            cursor.execute(
                "SELECT id FROM containers WHERE scene_id = ? AND parent_container_id IS NULL",
                (id_cena,)
            )
            container_ids = cursor.fetchall()

        # Reconstruir containers da cena
        for cont_row in container_ids:
            cont_id = cont_row[0]
            container_objeto = self.save_container.carregar_container(cont_id)
            if container_objeto:
                nova_cena.adicionar_container(container_objeto)

        nova_cena.relacoes = self.save_relation.carregar_relacao(id_cena)
        return nova_cena


class SaveContainer:
    def __init__(self):
        self.save_investigation = SaveInvestigation()
        self.save_tag = SaveTag()

    def salvar_container(self, id_cena: int, container: Container, id_parent_container: int = None) -> int:
        lista_elementos = []
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO containers (nome, descricao, scene_id, parent_container_id) VALUES (?, ?, ?, ?)",
                (container.nome, container.descricao, id_cena, id_parent_container)
            )
            container_id = cursor.lastrowid

            # Salva os elementos do container
            for elemento in container.elementos:
                cursor.execute(
                    "INSERT INTO elements (nome, tipo, descricao, container_id) VALUES (?, ?, ?, ?)",
                    (elemento.nome, elemento.tipo, elemento.descricao, container_id)
                )
                elem_id = cursor.lastrowid
                lista_elementos.append((elem_id, elemento))
            conn.commit()

            for elem_id, elemento in lista_elementos:
                if elemento.investigacao:
                    self.save_investigation.salvar_investigacao(elem_id, elemento.investigacao)
                if elemento.tags:
                    self.save_tag.salvar_tags(elem_id, elemento.tags)

        # Função recursiva para salvar os subcontainers
        for subcontainer in container.container:
            self.salvar_container(id_cena, subcontainer, id_parent_container=container_id)

        return container_id

    def carregar_container(self, id_container: int) -> Container:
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

            # Recuperar os elementos do container
            cursor.execute(
                "SELECT id, nome, tipo, descricao FROM elements WHERE container_id = ?",
                (id_container,)
            )
            elementos_rows = cursor.fetchall()

            for elem_id, nome, tipo, desc in elementos_rows:
                novo_elemento = Element(nome=nome, tipo=tipo, descricao=desc)
                novo_elemento.investigacao = self.save_investigation.carregar_investigacao(elem_id)
                novo_elemento.tags = self.save_tag.carregar_tags(elem_id)
                novo_container.adicionar_elemento(novo_elemento)

            # Recuperar subcontainers
            cursor.execute(
                "SELECT id FROM containers WHERE parent_container_id = ?",
                (id_container,)
            )
            sub_ids = cursor.fetchall()

        # Faz a busca nos subcontainers
        for sub_row in sub_ids:
            sub_id = sub_row[0]

            novo_sub_container = self.carregar_container(sub_id)

            if novo_sub_container:
                novo_container.adicionar_container(novo_sub_container)

        return novo_container


class SaveElement:
    def __init__(self):
        self.save_investigation = SaveInvestigation()
        self.save_tag = SaveTag()

    def salvar_elemento(self, elemento: Element, id_cena: int = None, id_container: int = None) -> int:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO elements (nome, tipo, descricao, scene_id, container_id) VALUES (?, ?, ?, ?, ?)",
                (elemento.nome, elemento.tipo, elemento.descricao, id_cena, id_container)
            )

            elem_id = cursor.lastrowid

            if elemento.investigacao:
                self.save_investigation.salvar_investigacao(elem_id, elemento.investigacao)

            conn.commit()

        if elemento.tags:
            self.save_tag.salvar_tags(elem_id, elemento.tags)

        return elem_id

    def carregar_elemento(self, id_elemento: int) -> Element:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                "SELECT nome, tipo, descricao FROM elements WHERE id = ?",
                (id_elemento,)
            )
            row = cursor.fetchone()

            if not row:
                return None

            elemento = Element(nome=row[0], tipo=row[1], descricao=row[2])
            elemento.investigacao = self.save_investigation.carregar_investigacao(id_elemento)
            elemento.tags = self.save_tag.carregar_tags(id_elemento)
            return elemento


class SaveInvestigation:
    def salvar_investigacao(self, element_id: int, investigacao: Investigation) -> int:
        if not investigacao:
            return None

        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO investigations (element_id, tipo, descricao) VALUES (?, ?, ?)",
                (element_id, investigacao.tipo, investigacao.descricao)
            )
            investigation_id = cursor.lastrowid

            for teste in investigacao.testes:
                cursor.execute(
                    """
                    INSERT INTO proficiencies (investigation_id, pericia, dt, sucesso, falha)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (investigation_id, teste.pericia, teste.dt, teste.sucesso, teste.falha)
                )

            conn.commit()

        return investigation_id

    def carregar_investigacao(self, element_id: int) -> Investigation:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                "SELECT id, tipo, descricao FROM investigations WHERE element_id = ?",
                (element_id,)
            )
            inv_row = cursor.fetchone()

            if not inv_row:
                return None

            inv_id, tipo, descricao = inv_row
            investigacao = Investigation(tipo=tipo, descricao=descricao)

            cursor.execute(
                "SELECT pericia, dt, sucesso, falha FROM proficiencies WHERE investigation_id = ?",
                (inv_id,)
            )
            testes_rows = cursor.fetchall()

            for pericia, dt, sucesso, falha in testes_rows:
                investigacao.adicionar_teste(pericia, dt, sucesso, falha)

        return investigacao

class SaveTag:
    def salvar_tags(self, element_id: int, tags: list):
        if not tags:
            return

        with get_connection() as conn:
            cursor = conn.cursor()

            for tag in tags:
                nome_tag = tag.nome

                cursor.execute(
                    "INSERT OR IGNORE INTO tags (nome) VALUES (?)",
                    (nome_tag,)
                )

                cursor.execute(
                    "SELECT id FROM tags WHERE nome = ?",
                    (nome_tag,)
                )

                tag_id = cursor.fetchone()[0]
                cursor.execute(
                    "INSERT OR IGNORE INTO element_tags (element_id, tag_id) VALUES (?, ?)",
                    (element_id, tag_id)
                )
            conn.commit()

    def carregar_tags(self, element_id: int) -> list:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                """SELECT t.nome FROM tags t JOIN element_tags et ON t.id = et.tag_id WHERE et.element_id = ?""",
                (element_id,)
            )
            rows = cursor.fetchall()
        return [row[0] for row in rows]

from domain.relation import Relation

class SaveRelation:
    def salvar_relacao(self, scene_id: int, origem_id: int, destino_id: int, tipo: str) -> int:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                """INSERT INTO relations (scene_id, origem_id, destino_id, tipo) VALUES (?, ?, ?, ?)""",
                (scene_id, origem_id, destino_id, tipo)
            )
            relation_id = cursor.lastrowid
            conn.commit()

        return relation_id

    def carregar_relacao(self, scene_id: int) -> list:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                """SELECT id, origem_id, destino_id, tipo FROM relations WHERE scene_id = ?""",
                (scene_id,)
            )
            rows = cursor.fetchall()

        relacoes = []
        for rel_id, origem_id, destino_id, tipo in rows:
            relacoes.append({
                "id": rel_id,
                "origem_id": origem_id,
                "destino_id": destino_id,
                "tipo": tipo
            })

        return relacoes
    
print("Dados Salvos")