def calcular(db, codigo):
    item = db["itens"][codigo]
    if item["tipo"] == "MP":
        return item["custo"]
    materiais = sum(quantidade * calcular(db, filho)
                    for filho, quantidade in db["estrutura"].get(codigo, {}).items())
    roteiro = db["roteiros"].get(codigo)
    mao_obra = 0
    if roteiro:
        centro = db["centros"][roteiro["centro"]]
        mao_obra = roteiro["tempo"] * centro["custo_hora"]
    return materiais + mao_obra


def mostrar(db):
    codigo = input("Código: ").strip().upper()
    if codigo not in db["itens"]:
        print("Item não encontrado.")
        return
    print("Custo padrão de", codigo, ": R$", round(calcular(db, codigo), 2))
