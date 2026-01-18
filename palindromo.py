# Verificador de palindromo

import re

def eh_palindromo(texto):
    # Remove tudo que nao seja letra ou numero e converte para minusculas
    s = re.sub(r'[^A-Za-z0-9]', '', texto).lower()
    return s == s[::-1]


def main():
    import sys
    if sys.stdin.isatty():
        texto = input('Digite a palavra ou frase: ').strip()
        res = eh_palindromo(texto)
        print('Sim' if res else 'Nao')
    else:
        exemplos = ['A man, a plan, a canal: Panama', 'python']
        for ex in exemplos:
            print(f'Entrada: {ex} ->', 'Sim' if eh_palindromo(ex) else 'Nao')


if __name__ == '__main__':
    main()
