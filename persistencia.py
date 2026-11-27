import json
from pathlib import Path

PASTA = Path(__file__).parent / "data"


def carregar(nome, padrao):
    caminho = PASTA / (nome + ".json")
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return padrao


def salvar(nome, dados):
    PASTA.mkdir(exist_ok=True)
    with open(PASTA / (nome + ".json"), "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)
