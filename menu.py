import itens
import estrutura
import estoque
import mps
import mrp
import ordens
import capacidade
import custos
import relatorios
import graficos
from utils import escolher


def cadastros(db):
    while True:
        print("\n1 Cadastrar item | 2 Listar | 3 Alterar | 4 Adicionar componente")
        print("5 Mostrar BOM | 6 Cadastrar centro | 7 Cadastrar roteiro | 0 Voltar")
        op = escolher("Opção: ", "01234567")
        if op == "0":
            return
        if op == "1": itens.cadastrar(db)
        elif op == "2": itens.listar(db)
        elif op == "3": itens.alterar(db)
        elif op == "4": estrutura.cadastrar(db)
        elif op == "5": estrutura.mostrar(db, input("Código: ").upper().strip())
        elif op == "6": capacidade.cadastrar_centro(db)
        elif op == "7": capacidade.cadastrar_roteiro(db)


def executar(db):
    while True:
        print("\n=== MRP II - PEDAL FORTE BICICLETAS ===")
        print("1 Cadastros | 2 Estoque | 3 MPS | 4 Executar MRP")
        print("5 Ordens | 6 CRP | 7 Custos | 8 CSV | 9 Gráficos | 0 Sair")
        op = escolher("Opção: ", "0123456789")
        if op == "0": return
        if op == "1": cadastros(db)
        elif op == "2":
            if escolher("[M]ovimentar ou [C]onsultar: ", "MC") == "M":
                estoque.registrar(db)
            else: estoque.consultar(db)
        elif op == "3":
            if escolher("[C]adastrar ou [L]istar: ", "CL") == "C":
                mps.cadastrar(db)
            else: mps.mostrar(db)
        elif op == "4":
            mrp.executar(db)
            mrp.mostrar(db)
        elif op == "5":
            escolha = escolher("[V]er [S]tatus [A]pontar: ", "VSA")
            if escolha == "V": ordens.listar(db)
            elif escolha == "S": ordens.mudar_status(db)
            else: ordens.apontar(db)
        elif op == "6": capacidade.mostrar(db)
        elif op == "7": custos.mostrar(db)
        elif op == "8": relatorios.exportar(db)
        elif op == "9": graficos.gerar(db)
