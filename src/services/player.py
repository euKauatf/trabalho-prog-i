# src/services/player.py

from src.models.player import Player # Importando a classe Player para criar os jogadores
from src.utils.terminal import clear # Importando a função de limpar o terminal, só pra dar um tchanzinho a mais
from src.services.pokemon import read_pokemons # Importando a função de ler os pokémons, pra mostrar o nome do pokémon do player no status

import time

# -> -> -> -> ->  -> -> -> -> ->
# <- Função que cria o player ->
# <- <- <- <- <-  <- <- <- <- <-
def get_player():
    validate = "N"
    
    user_name = input("Olá! Qual será o seu nome?\nNome: ")

    # Validando o nome do player
    while (validate != "S"):
        validate = input(f'Tem certeza de que "{user_name}" será o seu nome? Digite "S" para sim e "N" para não:\nEscolha: ').upper()

        if (validate == "N"):
            user_name = input("Então qual será o seu nome? ")

    # Criando o player com o nome escolhido e um pokemon inicial vazio
    player = Player(
        name = user_name,
        wins = 0,
        looses = 0,
        pokemon_id= -1
    )

    clear()
    print("Salvando...")
    time.sleep(1)
    clear()

    return player

# -> -> -> ->  -> -> -> -> ->
# <- Função que cria a CPU ->
# <- <- <- <-  <- <- <- <- <-
def get_bot():
    cpu = Player(
        name = "cpu",
        wins = 0,
        looses = 0,
        pokemon_id = -2
    )

    return cpu

# -> -> -> -> -> -> ->  -> -> -> -> -> -> ->
# <- Função que mostra o status do player ->
# <- <- <- <- <- <- <-  <- <- <- <- <- <- <-
def show_status(player):
    all_pokemons = read_pokemons()
    clear()

    print("=======MEUS STATUS========")
    print(f"- Nome: {player.name}")
    print(f"- Vitórias: {player.wins}")
    print(f"- Derrotas: {player.looses}")
    if (player.pokemon_id != -1):
        print(f"- Pokémon: {all_pokemons[player.pokemon_id].name}")
    else:
        print(f"- Pokémon: Nenhum")
    print("=======MEUS STATUS========")
    
    input("\nPressione ENTER para retornar ao menu principal.")