
def calcular_imc():
    try:
        altura = float(input('Altura em metros[Exemplo: 1.74]: '))
        peso = float(input('Peso em kg[Exemplo: 65]: '))

        if altura <= 0 or peso <= 0:
                print('A altura e o peso devem ser valores positivos.')
                return None, None # o return foi usado para evitar que o programa continuasse dps de receber uns valor paia tipo 0, que nao faria sentido 
                

        return altura, peso
    except ValueError:
        print('Entrada inválida. Por favor, digite apenas números')
        return None, None


def classificar_imc(imc):
    if imc < 18.5:
        return 'Abaixo do peso'
    elif 18.5 <= imc <= 24.9:
        return '\033[92mPeso normal\033[0m'
    elif 25 <= imc <= 29.9:
        return 'Sobrepeso'
    elif 30 <= imc <= 34.9:
        return 'Obesidade grau 1'
    elif 35 <= imc <= 39.9:
        return 'Obesidade grau 2'
    else:
        return '\033[91mObesidade grau 3 (mórbida)\033[0m'
    

def imc_final():
    altura, peso = calcular_imc()
    if altura is not None and peso is not None:
        imc = peso / (altura ** 2)
        print(f'Seu IMC é {imc:.2f}')

        classificacao = classificar_imc(imc)
        print(f'Classificação: {classificacao}')

imc_final()


