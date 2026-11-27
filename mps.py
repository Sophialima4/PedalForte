from persistencia import salvar
from utils import numero


def cadastrar(db):
    codigo = input("Produto acabado (PA): ").strip().upper()
    if codigo not in db["itens"] or db["itens"][codigo]["tipo"] != "PA":
        print("Informe um produto acabado cadastrado.")
        return
    db["mps"][codigo] = [numero("Demanda semana " + str(i) + ": ")
                          for i in range(1, 9)]
    salvar("mps", db["mps"])
    print("MPS salvo!")


def mostrar(db):
    for codigo, semanas in db["mps"].items():
        print(codigo, semanas)
