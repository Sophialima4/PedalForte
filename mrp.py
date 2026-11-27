from persistencia import salvar


def executar(db):
    
    db["ordens"] = [o for o in db["ordens"] if o["status"] != "PLANEJADA"
                    and o["status"] != "ATRASADA"]
    itens = db["itens"]
    bruto = {codigo: [0] * 8 for codigo in itens}
    for codigo, demanda in db["mps"].items():
        if codigo in bruto and itens[codigo]["tipo"] == "PA":
            bruto[codigo] = demanda[:8]
    registros = {}
    for tipo in ("PA", "SA", "MP"):
        for codigo, item in itens.items():
            if item["tipo"] != tipo:
                continue
            programados = [0] * 8
            for ordem in db["ordens"]:
                if (ordem["item"] == codigo and
                        ordem["status"] in ("FIRME", "LIBERADA") and
                        1 <= ordem["entregar"] <= 8):
                    programados[ordem["entregar"] - 1] += ordem["quantidade"]
            projetado, liquido = [], []
            recebimentos, liberacoes = [0] * 8, [0] * 8
            saldo = db["estoque"].get(codigo, 0)
            for semana in range(8):
                falta = max(0, bruto[codigo][semana] + item["seguranca"]
                            - saldo - programados[semana])
                receber = max(falta, item["lote"]) if falta > 0 else 0
                saldo += programados[semana] + receber - bruto[codigo][semana]
                liquido.append(falta)
                recebimentos[semana] = receber
                projetado.append(saldo)
                if receber > 0:
                    entrega = semana + 1
                    liberar = entrega - item["lead"]
                    status = "ATRASADA" if liberar < 1 else "PLANEJADA"
                    prefixo = "OC" if tipo == "MP" else "OP"
                    usados = [int(o["id"].split("-")[1])
                              for o in db["ordens"] if o["id"].startswith(prefixo + "-")]
                    identificador = f"{prefixo}-{max(usados, default=0) + 1:04d}"
                    db["ordens"].append({"id": identificador, "tipo": prefixo,
                        "item": codigo, "quantidade": receber, "liberar": liberar,
                        "entregar": entrega, "status": status})
                    if 1 <= liberar <= 8:
                        liberacoes[liberar - 1] += receber
                    else:
                        print("ATENÇÃO: ordem atrasada:", identificador)
                    for filho, qtd in db["estrutura"].get(codigo, {}).items():
                        if filho in bruto and 1 <= liberar <= 8:
                            bruto[filho][liberar - 1] += receber * qtd
            registros[codigo] = {"bruta": bruto[codigo],
                "programados": programados, "projetado": projetado,
                "liquida": liquido, "recebimentos": recebimentos,
                "liberacoes": liberacoes}
        
            for ordem in db["ordens"]:
                if (ordem["item"] == codigo and
                        ordem["status"] in ("FIRME", "LIBERADA") and
                        1 <= ordem["liberar"] <= 8):
                    for filho, qtd in db["estrutura"].get(codigo, {}).items():
                        if filho in bruto:
                            bruto[filho][ordem["liberar"] - 1] += ordem["quantidade"] * qtd
    db["registros"] = registros
    salvar("ordens", db["ordens"])
    print("MRP calculado para", len(registros), "itens.")


def mostrar(db):
    codigo = input("Código do item: ").strip().upper()
    registro = db.get("registros", {}).get(codigo)
    if not registro:
        print("Execute o MRP primeiro ou confira o código.")
        return
    print("Semanas:       ", list(range(1, 9)))
    for nome, valores in registro.items():
        print(nome.ljust(16), [round(v, 2) for v in valores])
