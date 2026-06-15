# src/services/battle.py

from src.services.pokemon import read_pokemons # Importando a função de ler os pokémons
from src.utils.terminal import clear
import time
import random # Importando random para escolher o pokémon da CPU e pra ataques

# -> -> -> -> ->  -> -> -> -> -> ->
# <- Função pra escolher pokemon ->
# <- <- <- <- <-  <- <- <- <- <- <-
def choose_pokemon():    
    all_pokemons = read_pokemons()
    section = "O"
    previous = 0
    page = 1
    poke_out = (len(all_pokemons) % 5) # Pokémons que sobraram depois de dividir por 5, pra calcular o número de páginas
    max_page = int(len(all_pokemons)//5) # Número de páginas, considerando página com 5 pokémons.
    if (poke_out != 0):
        max_page += 1

    # Loop para mostrar os pokémons em páginas de 5, e escolher o pokémon do player
    while (not (section.isnumeric())):
        clear()
        print("====================================POKEMONS====================================")
        for i in range(previous, previous+5):
            if (i < len(all_pokemons)):
                print(f"- {int(all_pokemons[i].index)+1}: {all_pokemons[i].name}. Tipo {all_pokemons[i].typo}, com {all_pokemons[i].hp} de HP, {all_pokemons[i].vel} de SPD e {all_pokemons[i].strength} de força")
            else:
                print()
        print(f"===================================PÁGINA {page}/{max_page}===================================\n")
        
        # Validando a escolha do player, se é pra avançar, retroceder ou escolher um pokémon pelo index
        section = input("Digite (A) para retroceder a página, (D) para avançar, ou o index do Pokémon\nEscolha: ").upper()

        if (section == "D"):
            if (page == max_page):
                previous = 0
                page = 1
            else:
                previous += 5
                page += 1
        elif (section == "A"):
            if (page == 1):
                previous = (max_page - 1) * 5
                page = max_page
            else:
                previous -= 5
                page -= 1

        elif (section.isnumeric()):
            if (int(section) < len(all_pokemons)):
                pokeuser_id = int(section)
            else:
                print("Este pokemon não está na lista. Selecione outro")
                time.sleep(1.5)
                section = "O"
        else:
            print("Por favor, digite uma opção válida.")
            time.sleep(1.5)

    # Validando a escolha do pokémon do player, se é o que ele quer mesmo
    validate = "N/A"
    while (validate != "S"):
        if (validate == "N"):
            pokeuser_id = int(input("Então qual será? Digite o ID: "))

        validate = input(f'"{all_pokemons[pokeuser_id-1].name}" será o seu Pokémon? Digite "S" para sim e "N" para não: ').upper()
    
    pokeuser_id -= 1

    time.sleep(1.5)
    clear()

    print(f"{all_pokemons[pokeuser_id].name} escolhido.")

    # Escolhendo o pokémon da CPU, garantindo que seja diferente do do player
    available_indices = [p.index for p in all_pokemons if p.index != pokeuser_id]
    pokecpu_id = int(random.choice(available_indices))

    time.sleep(1.5)
    print(f"\nO computador escolheu o Pokémon {all_pokemons[pokecpu_id].name}!")
    time.sleep(2.3)

    return pokeuser_id, pokecpu_id


# -> -> -> -> ->  -> -> -> -> ->
# <- Função que cria o player ->
# <- <- <- <- <-  <- <- <- <- <-
def pokemon_battle(player, cpu):
    all_pokemons, player_pokemon, cpu_pokemon, player_flee, cpu_flee, turn, player_dodging, cpu_dodging = reset_battle(player, cpu)

    print(f"{player_pokemon.name} Vs. {cpu_pokemon.name} !")
    time.sleep(2)

    while (player_pokemon.hp > 0 and cpu_pokemon.hp > 0):
        clear()
        print(f'''=========STATUS=========
- {player_pokemon.name} (HP: {player_pokemon.hp})
- {cpu_pokemon.name} (HP: {cpu_pokemon.hp})
=========STATUS=========\n''')

        # TURNO DO PLAYER é quando turn = 0
        if (turn == 0):
            cpu_flee = random.randint(0, 20)
            print("=======SEU TURNO=======")
            choose = int(input('''= O que deseja fazer? =
=      (1) Atacar     =
=     (2) Esquivar    =
=      (0) Correr     =
=======SEU TURNO=======
Escolha: '''))
            print()
            if (choose == 1):
                attack(player_pokemon, cpu_pokemon, cpu_dodging)
                cpu_dodging = False
                turn = 1
                time.sleep(3)
            elif (choose == 2):
                player_dodging = esquivar(player_pokemon)
                turn = 1
                time.sleep(3)
            elif (choose == 0):
                player_flee = fugir()
                if player_flee == 1: 
                    player_pokemon.hp = 0
            else:
                print("Comando não encontrado. Tente novamente")
                time.sleep(1.5)


        # TURNO DA CPU é quando turn = 1
        elif (turn == 1):
            print(f"======TURNO DA CPU======")

            time.sleep(2.5)
            choose = random.randint(0, 10)
            
            print()

            if (choose >= 0 and choose <= 7):
                attack(cpu_pokemon, player_pokemon, player_dodging)
                player_dodging = False
                turn = 0
            elif (choose > 7):
                cpu_dodging = esquivar(cpu_pokemon)
                turn = 0
            time.sleep(3.5)

        # CONDIÇÕES DE VITÓRIA
        victory_conditions(player, player_pokemon, cpu, cpu_pokemon, player_flee, cpu_flee)

    input("Digite ENTER para encerrar a batalha.")

# -> -> -> -> ->  -> -> -> -> ->
# <- Função que reseta rounds ->
# <- <- <- <- <-  <- <- <- <- <-
def reset_battle(player, cpu):
    all_pokemons = read_pokemons()
    player_pokemon = all_pokemons[player.pokemon_id]
    player_pokemon.hp = int(player_pokemon.hp)
    cpu_pokemon = all_pokemons[cpu.pokemon_id]
    cpu_pokemon.hp = int(cpu_pokemon.hp)
    player_flee = 0
    cpu_flee = 0
    turn = 0
    player_dodging = False
    cpu_dodging = False
    clear()

    return all_pokemons, player_pokemon, cpu_pokemon, player_flee, cpu_flee, turn, player_dodging, cpu_dodging


def player_loose(player, cpu):
    player.looses += 1
    cpu.wins += 1
    now_status(player, cpu)

def player_win(player, cpu):
    player.wins += 1
    cpu.looses += 1
    now_status(player, cpu)

def now_status(player, cpu):
    print("\n=== PLACAR GERAL ===")
    print(f"{player.name}: {player.wins} vitórias e {player.looses} derrotas.")
    print(f"{cpu.name}: {cpu.wins} vitórias e {cpu.looses} derrotas.")



def attack(attacker, target, target_is_dodging):
    if target_is_dodging:
        print(f"{target.name} se esquivou!")
        return

    damage = int(attacker.strength)
    
    if attacker.typo in str(target.weak):
        print(f"O tipo de {attacker.typo} é super efetivo contra {target.name}! Dano multiplicado em 1.5x")
        damage = int(damage * 1.5)
    
    print(f"{attacker.name} causou {damage} de dano a {target.name}!")

    target.hp -= damage
    if (target.hp < 0):
        target.hp = 0

    print(f"{target.name} agora possui {target.hp} de vida!")



def esquivar(pokemon):
    print(f"{pokemon.name} tentou se esquivar!")
    esquiva = random.randint(0, 3)

    if (esquiva == 3):
        print("A esquiva foi um sucesso! (Imune ao próximo ataque)")
        return True

    else:
        print("Mas sem sucesso...")
        return False



def fugir():
    fs = int(input("Você tem certeza disso? Fugir contabilizará como derrota. Digite (0) para não e (1) para sim.\n"))
    return fs

def victory_conditions(player, player_pokemon, cpu, cpu_pokemon, player_flee, cpu_flee):
    if (player_flee == 1 and cpu_flee == 1):
        print("\nAmbos fugiram. Empate!")
        return True

    elif (player_flee == 1):
        print("\nVocê fugiu! Vitória para a CPU!")
        player_loose(player, cpu)
        return True
        
    elif (player_pokemon.hp <= 0):
        print(f"\n{player_pokemon.name} desmaiou! Vitória para a CPU!")
        player_loose(player, cpu)
        return True

    elif (cpu_pokemon.hp <= 0):
        print(f"\n{cpu_pokemon.name} desmaiou! Vitória para {player.name}!")
        player_win(player, cpu)
        return True

    elif (cpu_flee == 1):
        print("\nA CPU fugiu de medo! Vitória sua!")
        player_win(player, cpu)
        return True

    return False