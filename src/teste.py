from domain.scene import Scene
from domain.element import Element
from domain.container import Container
from domain.investigation import Investigation
from domain.relation import Relation
from domain.tags import Tags

cenas = []

def teste_cena():
    for i, cena in enumerate(cenas):
        print(f"[{i}] - {cena.nome}")

def teste_adicionar_cena():
    titulo = input("Insira o Titulo da Cena: ")

while True:
    print(" -- INICIO -- ")
    print("1 - Listar Cenas")
    print("2 - Selecionar Cena")
    print("3 - Adicionar Cena")
    inicio = input("0 - Sair\n")

    if inicio == "1":
        teste_cena()

    elif inicio == "0":
        break

