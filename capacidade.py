from persistencia import salvar
from utils import numero


def cadastrar_centro(db):
    codigo = input("Código do centro: ").strip().upper()
    if not codigo or codigo in db["centros"]:
        print("Código vazio ou já cadastrado.")
        return
    db["centros"][codigo] = {
        "descricao": input("Descrição: "),
        "capacidade": numero("Horas disponíveis por semana: "),
        "custo_hora": numero("Custo por hora: ")}
    salvar("centros", db["centros"])


def cadastrar_roteiro(db):
    codigo = input("Item fabricado: ").strip().upper()
    centro = input("Centro de trabalho: ").strip().upper()
    if (codigo not in db["itens"] or
            db["itens"][codigo]["tipo"] == "MP" or
            centro not in db["centros"]):
        print("Item ou centro inválido.")
        return
    db["roteiros"][codigo] = {
        "centro": centro, "tempo": numero("Horas por unidade: ")}
    salvar("roteiros", db["roteiros"])


def calcular(db):
    cargas = {centro: [0] * 8 for centro in db["centros"]}
    for ordem in db["ordens"]:
        if ordem["tipo"] != "OP" or ordem["status"] == "ENCERRADA":
            continue
        roteiro = db["roteiros"].get(ordem["item"])
        semana = ordem["liberar"]
        if roteiro and 1 <= semana <= 8:
            cargas[roteiro["centro"]][semana - 1] += (
                ordem["quantidade"] * roteiro["tempo"])
    return cargas


def mostrar(db):
    for centro, semanas in calcular(db).items():
        capacidade = db["centros"][centro]["capacidade"]
        print("\nCentro:", centro, "Capacidade:", capacidade)
        for i, carga in enumerate(semanas, 1):
            print("Semana", i, "Carga:", round(carga, 2),
                  "SOBRECARGA" if carga > capacidade else "OK")
