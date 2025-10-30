import random
lista = ['palmito', 'turques', 'formula', 'magico', 'explora', 'tragico', 'acordes', 'gordice']
palavra = palavra2 = random.choice (lista)
certo = list(palavra)


d0 = str('-')
d1 = str('-')
d2 = str('-')
d3 = str('-')
d4 = str('-')
d5 = str('-')
d6 = str('-')

certo[0] = d0
certo[1] = d1
certo[2] = d2
certo[3] = d3
certo[4] = d4
certo[5] = d5
certo[6] = d6

print ('Vamos jogar! tente adivinhar a palavra:')
print ('-----')

while True:
    l1 = str (input('Digite uma letra: '))

    if l1.isdigit():
        print ('Você digitou um número...')
    elif len(l1) !=1:
        print('Você digitou mais de uma letra...')
    else:
        if l1 in palavra:
            l1r = palavra.find(l1)
            certo[l1r] = l1
        else:
            print (f'Não tem a letra "{l1}" na palavra.')
        print ('\033[33m{}{}{}{}{}{}{}\033[m' .format(certo[0], certo[1], certo[2], certo[3], certo[4], certo[5], certo[6]))

        escolha = str(input('Deseja tentar acertar? '))[0].upper()
        if escolha == 'S':
            break

tentativa = str (input('Qual é a palavra? ')).lower
if tentativa == palavra2:
    print ('Parabéns, você acertou!')
            
elif tentativa != palavra2:
    print ('Que pena, você errou!')
    print (f'A palavra era: {palavra}')
            
    