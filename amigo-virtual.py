#ideia inicial(não significa ser o projeto final)
import time

#Apresentações
print('Olá sou seu amigo virtual, é um prazer lhe conhecer :D')
time.sleep(2)
nome_jogador = input('Vamos se apresentar, qual é seu nome? ')
time.sleep(2)

confimar_nome = input(f'Seu nome é {nome_jogador}?'+' '+'s/n ')

confimar_nome.lower()
time.sleep(1)

if confimar_nome == 's':
    print(f'Prazer lhe conhecer {nome_jogador}!')
else:
    nome_jogador=input('Repita seu nome novamente: ')

print(f'Prazer lhe conhecer {nome_jogador}! :)')

#Primeira pergunta - melhorar a amizade
print('')