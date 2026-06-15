# main.py

from src.services.pokemon import generate_pokemons, read_pokemons # Importando as funções de criação e leitura de pokémons
from src.services.player import get_player, get_bot # Importando as funções de criação e leitura de pokémons
from src.utils.interface import menu # Importando a função do menu
from src.utils.terminal import clear # Importando a função de limpar o terminal, só pra dar um tchanzinho a mais

import time # Importando a biblioteca de tempo pra medir o quanto demora pra criar e ler os pokémons

# -> -> -> -> -> -> -> -> -> -> -> ->
# <- Função pra dar a luz pro jogo ->
# <- <- <- <- <- <- <- <- <- <- <- <-
def main():
    print("Processando dados. Aguarde...")
    time.sleep(1.5)
    clear()
    
    # Gerando os pokemons no comecinho
    generate_pokemons(100)

    input("Pressione ENTER para continuar.\n")
    clear()

    # Pegando o player e a CPU (lá ele)
    player = get_player()
    cpu = get_bot()

    menu(player, cpu)


clear()
main()