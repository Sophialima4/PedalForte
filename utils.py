def numero(mensagem, minimo=0, inteiro=False):
    while True:
        try:
            texto = input(mensagem).replace(",", ".")
            valor = int(texto) if inteiro else float(texto)
            if valor < minimo:
                print("Valor abaixo do mínimo permitido.")
                continue
            return valor
        except ValueError:
            print("Digite um número válido.")


def escolher(mensagem, opcoes):
    while True:
        valor = input(mensagem).strip().upper()
        if valor in opcoes:
            return valor
        print("Opção inválida.")
