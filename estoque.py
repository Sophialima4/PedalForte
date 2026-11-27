from datetime import date
from persistencia import salvar
from utils import numero, escolher


def movimentar(db, codigo, tipo, quantidade, documento):
    if codigo not in db["itens"]:
        print("Item inexistente.")
        return False
    saldo = db["estoque"].get(codigo, 0)
    if tipo == "E":
        novo = saldo + quantidade
    elif tipo == "S":
        novo = saldo - quantidade
    elif tipo == "A":
        novo = quantidade  
    else:
        print("Tipo inválido.")
        return False
    if novo < 0:
        print("Saldo insuficiente. Atual:", saldo)
        return False
    db["estoque"][codigo] = novo
    db["movimentos"].append({"data": date.today().isoformat(),
        "item": codigo, "tipo": tipo, "quantidade": quantidade,
        "documento": documento, "saldo": novo})
    salvar("estoque", db["estoque"])
    salvar("movimentos", db["movimentos"])
    return True


def registrar(db):
    codigo = input("Código: ").strip().upper()
    tipo = escolher("[E]ntrada [S]aída [A]juste: ", "ESA")
    quantidade = numero("Quantidade (ajuste = novo saldo): ")
    documento = input("Documento/motivo: ")
    if movimentar(db, codigo, tipo, quantidade, documento):
        print("Movimentação registrada.")


def consultar(db):
    codigo = input("Código: ").strip().upper()
    if codigo not in db["itens"]:
        print("Item inexistente.")
        return
    saldo = db["estoque"].get(codigo, 0)
    print("Saldo:", saldo)
    if saldo < db["itens"][codigo]["seguranca"]:
        print("ALERTA: abaixo do estoque de segurança!")
    for mov in db["movimentos"]:
        if mov["item"] == codigo:
            print(mov["data"], mov["tipo"], mov["quantidade"],
                  "Saldo:", mov["saldo"], mov["documento"])
