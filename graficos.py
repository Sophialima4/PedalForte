from pathlib import Path
from capacidade import calcular

PASTA = Path(__file__).parent / "data"


def gerar(db):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Instale matplotlib: pip install matplotlib")
        return
    itens = list(db["itens"])
    if itens:
        plt.figure(figsize=(11, 5))
        pos = list(range(len(itens)))
        plt.bar([x - 0.2 for x in pos], [db["estoque"].get(i, 0) for i in itens],
                width=0.4, label="Saldo")
        plt.bar([x + 0.2 for x in pos], [db["itens"][i]["seguranca"] for i in itens],
                width=0.4, label="Segurança")
        plt.xticks(pos, itens, rotation=45)
        plt.legend()
        plt.tight_layout()
        plt.savefig(PASTA / "grafico_estoque.png")
        plt.show()
    codigo = input("Item para gráfico de estoque projetado (Enter pula): ").upper().strip()
    registro = db.get("registros", {}).get(codigo)
    if registro:
        plt.figure()
        plt.plot(range(1, 9), registro["projetado"], marker="o", label="Projetado")
        plt.axhline(db["itens"][codigo]["seguranca"], linestyle="--", label="Segurança")
        plt.legend()
        plt.savefig(PASTA / "grafico_projetado.png")
        plt.show()
    op = [0] * 8
    oc = [0] * 8
    for ordem in db["ordens"]:
        semana = ordem["entregar"]
        if 1 <= semana <= 8 and ordem["status"] != "ENCERRADA":
            (op if ordem["tipo"] == "OP" else oc)[semana - 1] += 1
    plt.figure()
    plt.bar(range(1, 9), op, label="OP")
    plt.bar(range(1, 9), oc, bottom=op, label="OC")
    plt.legend()
    plt.savefig(PASTA / "grafico_ordens.png")
    plt.show()
    for centro, cargas in calcular(db).items():
        capacidade = db["centros"][centro]["capacidade"]
        plt.figure()
        plt.bar(range(1, 9), cargas,
                color=["red" if c > capacidade else "steelblue" for c in cargas])
        plt.axhline(capacidade, linestyle="--", label="Capacidade")
        plt.title(centro)
        plt.legend()
        plt.savefig(PASTA / ("grafico_" + centro + ".png"))
        plt.show()
    print("Gráficos salvos na pasta data/.")
