from database.connection import init_db
from database.save_data import SaveScene
from domain.scene import Scene
from domain.element import Element

init_db() 

while True: 
    print("------------ TESTE ------------")
    print(" 1 - SALVAR CENA")
    entrada = input("2 - Carregar Cena ID\n\n")

    if entrada == "1":
        titulo_cena = input("Nome da Cena: ")
        nova_cena = Scene(titulo_cena)

        nome_elemento = input("Nome elemento: ")
        tipo_elemento = input("Tipo elemento: ")
        descricao_elemento = input("Descrição elemento: ")

        elemento1 = Element(nome_elemento, tipo_elemento, descricao_elemento)

        nome_elemento = input("Nome elemento: ")
        tipo_elemento = input("Tipo elemento: ")
        descricao_elemento = input("Descrição elemento: ")

        elemento2 = Element(nome_elemento, tipo_elemento, descricao_elemento)

        nova_cena.adicionar_elemento(elemento1)
        nova_cena.adicionar_elemento(elemento2)

        repo = SaveScene()
        cena_id = repo.salvar_cena(nova_cena)

        print(f"A Cena[{nova_cena.titulo}] foi salva com id [{cena_id}]")

    elif entrada == "2":
        repo = SaveScene()
        cena_id = int(input("Insira o ID da Cena: "))
        cena = repo.carregar_cena_id(cena_id)
        print(f"Cena é [{cena.titulo}]: ")
        for elemento in cena.elementos:
            print(f"Elemento: {elemento.nome} Tipo: {elemento.tipo}")

    else:
        break