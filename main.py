# Importando as funções para uso
from classes.functions.pokemon_functions import generate_pokemons
from classes.functions.pokemon_functions import read_pokemons

generate_pokemons(5) # Gerando 5 pokémons

all_pokemons = read_pokemons() # Lendo 5 pokémons

print("\nRESULTADOS")

# Imprimindo todos só pra teste
for i in range(0, len(all_pokemons)):
    print(f"{all_pokemons[i].name}: {all_pokemons[i].typo}, {all_pokemons[i].hp}hp, {all_pokemons[i].vel}spd")