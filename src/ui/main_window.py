import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, 
    QHBoxLayout, QLabel, QListWidget, QLineEdit, 
    QTextEdit, QPushButton
)

from database.connection import init_db
from database.save_data import SaveScene, SaveElement
from domain.element import Element

class MainWindow(QMainWindow):
    def __init__(self, cena_id=1):
        super().__init__()

        #init_db()
        self.save_scene = SaveScene()
        self.save_element = SaveElement()
        self.cena_id = cena_id

        # Mapeamento do item da lista para o objeto no banco
        self.elementos_carregados = []

        self.setWindowTitle("RPG Scene Builder - Painel Principal")
        self.resize(800, 500)

        # layout da esquerda
        self.label_titulo_cena = QLabel("Cena: Carregando...")
        
        self.lista_elementos = QListWidget()
        self.lista_elementos.itemSelectionChanged.connect(self.ao_selecionar_elemento)

        self.lista_containers = QListWidget()

        layout_esquerda = QVBoxLayout()
        layout_esquerda.addWidget(self.label_titulo_cena)
        layout_esquerda.addWidget(QLabel("Elementos da Cena:"))
        layout_esquerda.addWidget(self.lista_elementos)
        layout_esquerda.addWidget(QLabel("Containers da Cena:"))
        layout_esquerda.addWidget(self.lista_containers)

        # layout da direita
        self.input_nome = QLineEdit()
        self.input_tipo = QLineEdit()
        self.input_descricao = QTextEdit()

        self.btn_salvar = QPushButton("Cadastrar Novo Elemento")
        self.btn_salvar.clicked.connect(self.salvar_novo_elemento)

        layout_direita = QVBoxLayout()
        layout_direita.addWidget(QLabel("Novo Elemento / Detalhes:"))
        layout_direita.addWidget(QLabel("Nome:"))
        layout_direita.addWidget(self.input_nome)
        layout_direita.addWidget(QLabel("Tipo:"))
        layout_direita.addWidget(self.input_tipo)
        layout_direita.addWidget(QLabel("Descrição:"))
        layout_direita.addWidget(self.input_descricao)
        layout_direita.addWidget(self.btn_salvar)

        # layout principal
        layout_principal = QHBoxLayout() 
        layout_principal.addLayout(layout_esquerda)
        layout_principal.addLayout(layout_direita)

        container = QWidget()
        container.setLayout(layout_principal)
        self.setCentralWidget(container)

        #carrega dados da cena
        self.carregar_cena()

    def carregar_cena(self):
        self.lista_elementos.clear()
        self.lista_containers.clear()
        self.elementos_carregados.clear()

        cena = self.save_scene.carregar_cena_id(self.cena_id)
        if not cena:
            self.label_titulo_cena.setText("Cena não encontrada")
            return

        self.label_titulo_cena.setText(f"Cena: {cena.titulo}")

        if cena.elementos:
            for elem in cena.elementos:
                self.lista_elementos.addItem(f"{elem.nome} ({elem.tipo})")
                self.elementos_carregados.append(elem)

        if hasattr(cena, 'containers') and cena.containers:
            for cont in cena.containers:
                self.lista_containers.addItem(f"{cont.nome} - {cont.descricao}")

    def ao_selecionar_elemento(self):
        linha = self.lista_elementos.currentRow()
        if linha < 0 or linha >= len(self.elementos_carregados):
            return

        elem = self.elementos_carregados[linha]
        self.input_nome.setText(elem.nome)
        self.input_tipo.setText(elem.tipo)
        self.input_descricao.setText(elem.descricao)

    def salvar_novo_elemento(self):
        nome = self.input_nome.text().strip()
        tipo = self.input_tipo.text().strip()
        descricao = self.input_descricao.toPlainText().strip()

        if not nome:
            return

        novo_elem = Element(nome=nome, tipo=tipo, descricao=descricao)
        self.save_element.salvar_elemento(novo_elem, scene_id=self.cena_id)

        self.input_nome.clear()
        self.input_tipo.clear()
        self.input_descricao.clear()

        self.carregar_cena()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = MainWindow(cena_id=1)
    janela.show()
    sys.exit(app.exec())