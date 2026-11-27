from persistencia import salvar
from estoque import movimentar
from utils import escolher


def listar(db):
    for o in db["ordens"]:
        print(o["id"], o["tipo"], o["item"], o["quantidade"],
              "Liberar:", o["liberar"], "Entregar:", o["entregar"],
              o["status"])


def mudar_status(db):
    identificador = input("ID da ordem: ").strip().upper()
    ordem = next((o for o in db["ordens"] if o["id"] == identificador), None)
    if not ordem:
        print("Ordem inexistente.")
        return
    novo = escolher("[F]irmar [L]iberar [E]ncerrar: ", "FLE")
    transicoes = {"PLANEJADA": "FIRME", "ATRASADA": "FIRME",
                  "FIRME": "LIBERADA", "LIBERADA": "ENCERRADA"}
    destino = {"F": "FIRME", "L": "LIBERADA", "E": "ENCERRADA"}[novo]
    if transicoes.get(ordem["status"]) != destino:
        print("Transição não permitida.")
        return
    if destino == "ENCERRADA" and ordem["tipo"] == "OP":
        print("Para encerrar uma OP, utilize o apontamento de produção.")
        return
    if destino == "ENCERRADA" and ordem["tipo"] == "OC":
        if not movimentar(db, ordem["item"], "E", ordem["quantidade"], ordem["id"]):
            return
    ordem["status"] = destino
    salvar("ordens", db["ordens"])
    print("Status atualizado.")


def apontar(db):
    identificador = input("ID da OP liberada: ").strip().upper()
    ordem = next((o for o in db["ordens"] if o["id"] == identificador), None)
    if not ordem or ordem["tipo"] != "OP" or ordem["status"] != "LIBERADA":
        print("É necessário informar uma OP LIBERADA.")
        return
    componentes = db["estrutura"].get(ordem["item"], {})
    for codigo, por_unidade in componentes.items():
        necessario = ordem["quantidade"] * por_unidade
        if db["estoque"].get(codigo, 0) < necessario:
            print("Falta componente:", codigo, "Necessário:", necessario)
            return
    for codigo, por_unidade in componentes.items():
        movimentar(db, codigo, "S", ordem["quantidade"] * por_unidade,
                   identificador)
    movimentar(db, ordem["item"], "E", ordem["quantidade"], identificador)
    ordem["status"] = "ENCERRADA"
    salvar("ordens", db["ordens"])
    print("Produção apontada e OP encerrada!")
