# src/services/player.py

from src.models.player import Player
from src.utils.terminal import clear
from src.services.pokemon import read_pokemons

import time

def get_player():
    validate = "N"
    
    user_name = input("Olá! Qual será o seu nome?\nNome: ")

    while (validate != "S"):
        validate = input(f'Tem certeza de que "{user_name}" será o seu nome? Digite "S" para sim e "N" para não:\nEscolha: ').upper()

        if (validate == "N"):
            user_name = input("Então qual será o seu nome? ")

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

def get_bot():
    cpu = Player(
        name = "cpu",
        wins = 0,
        looses = 0,
        pokemon_id = -2
    )

    return cpu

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