# main.py

from src.services.pokemon import generate_pokemons, read_pokemons
from src.services.player import get_player, get_bot
from src.utils.interface import menu
from src.utils.terminal import clear

import time

def main():
    print("Processando dados. Aguarde...")
    time.sleep(1.5)
    clear()
    
    generate_pokemons(18)

    input("Pressione ENTER para continuar.\n")
    clear()

    player = get_player()
    cpu = get_bot()

    menu(player, cpu)


clear()
main()