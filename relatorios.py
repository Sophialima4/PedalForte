import csv
from pathlib import Path

PASTA = Path(__file__).parent / "data"


def exportar(db):
    with open(PASTA / "relatorio_estoque.csv", "w", newline="", encoding="utf-8") as arq:
        escritor = csv.writer(arq)
        escritor.writerow(["codigo", "descricao", "saldo", "seguranca"])
        for codigo, item in db["itens"].items():
            escritor.writerow([codigo, item["descricao"],
                              db["estoque"].get(codigo, 0), item["seguranca"]])
    with open(PASTA / "relatorio_ordens.csv", "w", newline="", encoding="utf-8") as arq:
        escritor = csv.writer(arq)
        escritor.writerow(["id", "tipo", "item", "quantidade", "liberar",
                           "entregar", "status"])
        for ordem in db["ordens"]:
            escritor.writerow([ordem[k] for k in ("id", "tipo", "item",
                "quantidade", "liberar", "entregar", "status")])
    print("Relatórios CSV salvos em data/.")
