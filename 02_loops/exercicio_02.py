while True:  
    print('\nVerificador de números inteiros primos')
    numero = int(input('Digite um número inteiro: '))

    primo_number = True
    if numero <= 1:
        primo_number = False
    else:
        for i in range(2, int(numero ** 0.5) + 1):
            if numero % i == 0:
                primo_number = False
                break

    if primo_number:
        print(f'{numero} é um número primo.')
    else:
        print(f'{numero} não é um número primo.')

    verificador = input('Deseja verificar outro número? Digite "s" para sim ou qualquer outra tecla para sair: ')
    if verificador.lower() != 's':
        print('Programa encerrado.')
        break  