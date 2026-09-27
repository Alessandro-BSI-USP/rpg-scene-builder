from database.connection import get_connection
from domain.scene import Scene
from domain.element import Element


class SaveScene:
    def salvar_cena(self, cena:Scene) -> int:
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
                elem = Element(nome=elem_row[0], tipo=elem_row[1], descricao=elem_row[2])
                nova_cena.adicionar_elemento(elem)

            return nova_cena
print("Dados Salvos")