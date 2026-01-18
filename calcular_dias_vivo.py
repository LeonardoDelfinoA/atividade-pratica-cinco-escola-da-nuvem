# Calcula quantos dias um individuo esta vivo de acordo com a data atual

from datetime import datetime, date, timedelta
from typing import Union


def dias_vivo(data_nascimento: Union[date, str]) -> int:
    """Calcula o numero de dias desde a data de nascimento ate hoje.

    Args:
        data_nascimento (date | str): data no formato YYYY-MM-DD ou um objeto date
    Returns:
        int: quantidade de dias vividos
    """
    if isinstance(data_nascimento, str):
        data_nascimento = datetime.strptime(data_nascimento, '%Y-%m-%d').date()
    hoje = date.today()
    if data_nascimento > hoje:
        raise ValueError('Data de nascimento no futuro')
    delta: timedelta = hoje - data_nascimento
    return int(delta.days)


def main():
    import sys
    if sys.stdin.isatty():
        s = input('Data de nascimento (YYYY-MM-DD): ').strip()
        dias = dias_vivo(s)
        print(f'Dias vivo: {dias}')
    else:
        exemplo = '1990-01-01'
        print(f'Exemplo: {exemplo} -> Dias vivo: {dias_vivo(exemplo)}')


if __name__ == '__main__':
    main()
