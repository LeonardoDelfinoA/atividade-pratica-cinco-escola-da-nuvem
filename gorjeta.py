# Calculadora de gorjeta

def calcular_gorjeta(valor_conta, porcentagem_gorjeta):
    """Retorna o valor da gorjeta.

    Args:
        valor_conta (float): valor total da conta
        porcentagem_gorjeta (float): porcentagem (ex: 10 para 10%)

    Returns:
        float: valor da gorjeta
    """
    if valor_conta < 0:
        raise ValueError('valor_conta deve ser nao-negativo')
    return (valor_conta * porcentagem_gorjeta) / 100.0


def main():
    # Modo interativo se o terminal for TTY, caso contrario usa exemplo
    import sys
    if sys.stdin.isatty():
        valor = float(input('Valor da conta: R$ ').strip())
        pct = float(input('Porcentagem da gorjeta (ex: 10 para 10%): ').strip())
    else:
        valor = 100.0
        pct = 10.0

    gorjeta = calcular_gorjeta(valor, pct)
    print(f'Gorjeta: R$ {gorjeta:.2f}')


if __name__ == '__main__':
    main()
