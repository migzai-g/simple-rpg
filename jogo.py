vida = 100 
pontos = 0
ataques = {'Orc': 'O orc acerta sua mão por 30 de dano.', 'Lobo': 'O lobo Morde Sua pernapor 30 de dano.', 'Vampiro': 'O vampiro suga seu sangue por 30 de dano.', 'Cavaleiro': 'O cavaleiro brande sua espada por 30 de dano.',
'Mago': 'O mago lanca uma magia por 30 de dano.', 'Serpente': 'A serpernte te envenena por 30 de dano.', 'Golem': 'O golem te joga pra longe por 30 de dano.', 'Gigante': 'O gigante te esmaga'}


monstros = ['Orc', 'Lobo', 'Vampiro', 'Cavaleiro', 'Mago', 'Serpente', 'Golem', 'Gigante']

for monstro in monstros:
    print(monstro)
    vida = vida - 30
    print(ataques[monstro])
    

    vida = vida + 19
    pontos = pontos + 1
    print(f'Vida: {vida}\n')

print(f'Seus pontos: {pontos}' )

