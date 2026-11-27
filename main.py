from persistencia import carregar
from menu import executar


def iniciar():
    db = {
        "itens": carregar("itens", {}),
        "estrutura": carregar("estrutura", {}),
        "estoque": carregar("estoque", {}),
        "movimentos": carregar("movimentos", []),
        "centros": carregar("centros", {}),
        "roteiros": carregar("roteiros", {}),
        "mps": carregar("mps", {}),
        "ordens": carregar("ordens", []),
        "registros": {},
    }
    executar(db)


if __name__ == "__main__":
    iniciar()
