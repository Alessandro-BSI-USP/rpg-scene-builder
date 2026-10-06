import sys
from database.connection import init_db
from ui.main_window import MainWindow
from PySide6.QtWidgets import QApplication

def main():
    init_db()
    
    app = QApplication(sys.argv)
    
    janela = MainWindow(cena_id=1)
    janela.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()