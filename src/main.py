from domain.scene import Scene
from domain.element import Element
from domain.container import Container
from domain.investigation import Investigation
from domain.relation import Relation
from domain.tags import Tags

cena = Scene("Casa Assombrada")

#Elementos
diario =  Element(
    "Diario antigo",
    "Pista",
    "Um diário encontrado embaixo da cama"
)

chave =  Element(
    "Chave",
    "Item",
    "Provavelmente abre alguma porta"
)

#Investigação
investigacao_diario = Investigation(
    tipo="Pista oculta",
    descricao="Exame detalhado das paginas e marcas magicas do diario"
)

investigacao_diario.adicionar_teste(
    pericia="Investigação",
    dt="12",
    sucesso="Voce encontra um fundo falso na capa contendo uma chave prateada",
    falha="Voce folheia o diário, mas não encontra nada além de anotações normais"
)

investigacao_diario.adicionar_teste(
    pericia="Arcanismo",
    dt="15",
    sucesso="Voce decifra os símbolos ocultos e descobre a palavra de comando do portal",
    falha="Voce não nota nenhuma alteração fisica no papel"
)

diario.associar_investigacao(investigacao_diario)


#Monta a Cena
casa = Container("Casa", "Uma casa assombrada a mais de 100 anos")
quarto = Container("Quarto", "Quarto de visita, não utilizado a muuuuito tempo")

cena.adicionar_container(casa)
casa.adicionar_container(quarto)
quarto.adicionar_elemento(diario)
quarto.adicionar_elemento(chave)

#cria a relação diario-chave
diario_chave = Relation(diario, chave, "CONTEM")
cena.adicionar_relacao(diario_chave)

#adicionar tags no diário
diario.adicionar_tag(Tags("Secreto"))
diario.adicionar_tag(Tags("Mágico"))
diario.adicionar_tag(Tags("Livro"))

chave.adicionar_tag(Tags("Secreto"))

# -------- RESULTADO --------
print(cena.titulo)


#Lista os elementos do quarto
for elemento in cena.container[0].container[0].elementos:
    print("elemento: ",elemento.nome)
    print("descrição: ",elemento.descricao)
print("")

#Lista os testes do diário que está no quarto
elemento = cena.container[0].container[0].elementos[0] # Cena -> Casa -> Quarto -> diário
if elemento.investigacao:
    print(f"Investigando: {elemento.nome}")
    print("Opções de teste disponíveis:")
    for teste in elemento.investigacao.testes:
        print(f"- Teste de {teste.pericia} (DT {teste.dt})")

print(" ---TAGS--- ")
for tag in elemento.tags:
    print(tag)


#Lista os testes do diário que está no quarto
relacoes = cena.relacao # Cena -> Relações
if relacoes:
    for relacao in relacoes:
        if relacao.origem == diario or relacao.destino == diario:
            print(f"Origem: {relacao.origem.nome} - Destino: {relacao.destino.nome} - Tipo: {relacao.tipo}")

filtrado = cena.filtrar_tag_cena(Tags("Secreto"))

print("--- ELEMENTOS ENCONTRADOS ---")
for elemento in filtrado:
    print(f"{elemento.nome} ({elemento.tipo}): {elemento.descricao}")