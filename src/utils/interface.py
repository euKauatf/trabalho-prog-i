# src/utils/interface.py

from src.services.battle import choose_pokemon, pokemon_battle
from src.services.player import show_status
from src.services.pokemon import menu_generate
from src.utils.terminal import clear
import time

def menu(player, cpu):
    option = -1

    while (option != 0):
        clear()
        option = int(input(f'''Olá, {player.name}! Escolha uma opção:
=================MENU=================
=         (1) Escolher Pokémon       =
=         (2) Batalhar               =
=         (3) Gerar Pokémons         =
=         (4) Meus Status            =
=         (0) Sair                   =
=================MENU=================
Escolha: '''))

        # OPÇÕES
        if (option == 1):
            input("\nIrei agora enviar uma lista com os Pokemóns registrados. Aperte ENTER para mostrar.\n")
            player.pokemon_id, cpu.pokemon_id = choose_pokemon()

        elif (option == 2):
            if (player.pokemon_id != -1):
                input("\nIrei agora te enviar para a batalha. Aperte ENTER para iniciar.\n")
                pokemon_battle(player, cpu)
            else:
                print("\nHm... Parece que você não possui um Pokémon! Escolha algum antes de batalhar.")
                time.sleep(2)

        elif (option == 3):
            clear()
            qtd_pokemons = int(input("Digite a quantidade de Pokemons que deseja gerar:\nQuantidade:"))

            while(qtd_pokemons < 2):
                qtd_pokemons = int(input(f"Você não poderá lutar se não houver no mínimo 2 Pokemóns!\nEscolha novamente: "))
            menu_generate(qtd_pokemons)

        elif (option == 4):
            input("\nIrei agora te levar até os status. Aperte ENTER para prosseguir.\n")
            show_status(player)

        elif (option == 0):
            exit = input("\nTem certeza que deseja sair? Digite (S) para sim e (N) para não\nEscolha: ").upper()
            if (exit == 'S'):
                clear()
                print("Espero que tenha gostado! Até a próxima.")
            elif (exit == 'N'):
                print("\nSabia que você não queria sair! Vamos lá...")
                option = -1
                time.sleep(2)
            else:
                print("\nDesculpe, não entendi! Voltando ao menu...")
                option = -1
                time.sleep(2)

        else:
            input("\nComando não encontrado. Aperte ENTER para tentar novamente.")