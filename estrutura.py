from persistencia import salvar
from utils import numero


def cadastrar(db):
    pai = input("Item pai: ").strip().upper()
    filho = input("Componente: ").strip().upper()
    itens = db["itens"]
    if pai not in itens or filho not in itens:
        print("Item não cadastrado.")
        return
    tipo_pai = itens[pai]["tipo"]
    tipo_filho = itens[filho]["tipo"]
    permitido = (tipo_pai == "PA" and tipo_filho in ("SA", "MP") or
                 tipo_pai == "SA" and tipo_filho == "MP")
    if not permitido:
        print("Combinação inválida: PA recebe SA/MP; SA recebe MP.")
        return
    quantidade = numero("Quantidade por unidade: ", minimo=0.000001)
    db["estrutura"].setdefault(pai, {})[filho] = quantidade
    salvar("estrutura", db["estrutura"])
    print("Componente cadastrado!")


def mostrar(db, codigo, nivel=0):
    if codigo not in db["itens"]:
        print("Item não encontrado.")
        return
    print("  " * nivel + codigo + " - " + db["itens"][codigo]["descricao"])
    for filho, quantidade in db["estrutura"].get(codigo, {}).items():
        print("  " * (nivel + 1) + "Quantidade:", quantidade,
              "| Nível:", nivel + 1)
        mostrar(db, filho, nivel + 1)
