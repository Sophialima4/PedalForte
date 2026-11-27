from persistencia import salvar
from utils import numero, escolher


def cadastrar(db):
    tipo = escolher("Tipo (PA/SA/MP): ", ("PA", "SA", "MP"))
    codigo = input("Código (ex.: PA-001): ").strip().upper()
    partes = codigo.split("-")
    if (len(partes) != 2 or partes[0] != tipo or
            not partes[1].isdigit() or not partes[1]):
        print("Código inválido para o tipo.")
        return
    if codigo in db["itens"]:
        print("Código já cadastrado.")
        return
    db["itens"][codigo] = {
        "descricao": input("Descrição: ").strip(), "tipo": tipo,
        "unidade": input("Unidade: ").strip(),
        "custo": numero("Custo unitário: "),
        "lead": numero("Lead time (semanas): ", inteiro=True),
        "seguranca": numero("Estoque de segurança: "),
        "lote": numero("Lote mínimo: ", minimo=0.000001),
    }
    db["estoque"][codigo] = 0
    salvar("itens", db["itens"])
    salvar("estoque", db["estoque"])
    print("Item cadastrado!")


def listar(db):
    for codigo, item in sorted(db["itens"].items()):
        print(codigo, "-", item["descricao"], "-", item["tipo"])


def alterar(db):
    codigo = input("Código: ").strip().upper()
    item = db["itens"].get(codigo)
    if not item:
        print("Item não encontrado.")
        return
    print("Altere os dados do item:")
    item["descricao"] = input("Descrição: ").strip()
    item["unidade"] = input("Unidade: ").strip()
    item["custo"] = numero("Custo unitário: ")
    item["lead"] = numero("Lead time: ", inteiro=True)
    item["seguranca"] = numero("Estoque de segurança: ")
    item["lote"] = numero("Lote mínimo: ", minimo=0.000001)
    salvar("itens", db["itens"])
    print("Item alterado!")
