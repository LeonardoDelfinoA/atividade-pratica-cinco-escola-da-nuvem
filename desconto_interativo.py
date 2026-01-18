# Calculadora de preco final apos desconto


def aplicar_desconto(preco_original, porcentagem_desconto):
    if preco_original < 0:
        raise ValueError('Preco original deve ser nao-negativo')
    desconto = (preco_original * porcentagem_desconto) / 100.0
    preco_final = preco_original - desconto
    return round(desconto, 2), round(preco_final, 2)


def main():
    import sys
    if sys.stdin.isatty():
        preco = float(input('Preco original: R$ ').strip())
        pct = float(input('Porcentagem de desconto (ex: 20 para 20%): ').strip())
    else:
        preco = 100.0
        pct = 15.0

    desconto, preco_final = aplicar_desconto(preco, pct)
    print(f'Valor do desconto: R$ {desconto:.2f}')
    print(f'Preco final: R$ {preco_final:.2f}')


if __name__ == '__main__':
    main()
