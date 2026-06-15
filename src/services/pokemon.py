# src/services/pokemon.py

import random # Importando a biblioteca random para escolhas aleatórias
import requests # Importando requests para requisições http
import time # Importanto time para poder analisar o tempo de demora
import os # Importando os para criar arquivos

from src.models.pokemon import Pokemon # Importando a classe Pokemon para criar eles
from src.utils.terminal import clear # Importando a função de limpar o terminal
from src.models.pokemon import pokemon_types # Importando os tipos de pokémon (fogo água e tals)


'''
Ao meu grupo: O que seria essa API que usei em "pokemon_names()"?
Basicamente, a api é como se fosse um "banco de dados" público, onde qualquer um pode pegar as informações
Observem que eu usei essa api para poder pegar os nomes dos pokemons. Não precisam saber o código todo, mas estou deixando comentado para caso tenham interesse.
'''

# -> -> -> -> ->  -> -> -> -> -> -> ->
# <- Função auxiliar que pega nomes ->
# <- <- <- <- <-  <- <- <- <- <- <- <-
def pokemon_names():
    url = "https://pokeapi.co/api/v2/pokemon?limit=1350" # Link a api (se clicar mostra os pokemons)
    response = requests.get(url) # Tentando puxar os dados da api pra usar

    if response.status_code == 200: # Se der bom
        dados = response.json() # Vai pegar o arquivo que a api mandou
        pokemon_list = dados["results"] # A lista vai conter todos os dados
        names = [poke["name"].title() for poke in pokemon_list] # E os nomes vao conter apenas o nome mesmo
        return names

    else: # Se der B.O (tipo se a net cair)
        print("Erro ao buscar Pokémon")

# -> -> -> -> ->  -> -> -> -> -> ->
# <- Função que gera os pokémons ->
# <- <- <- <- <-  <- <- <- <- <- <-
def generate_pokemons(qtd: int):
    start = time.time()

    # Criando um novo arquivo de texto
    os.makedirs("data", exist_ok=True)
    with open("data/pokemons.txt", "w") as file:
        names = pokemon_names() # Pegando o nome de todos os pokémons

        for i in range(0, qtd): # Criando um pokémon novo "qtd" vezes
            pokemon_type = random.choice(pokemon_types) # Pegando o elemento

            index = i
            hp = random.randint(75, 750)
            vel = random.randint(0, 100)
            strength = random.randint(1, 200)
            weight_kg = round(random.uniform(0, 1000), 2)
            height_m = round(random.uniform(0, 20), 2)
            name = random.choice(names)
            typo = pokemon_type["name"]
            weak = pokemon_type["weak"]
            strong = pokemon_type["strong"]

            file.write(f"{index}|{name}|{typo}|{hp}|{strength}|{weight_kg}|{height_m}|{vel}|{weak}|{strong}\n")

    # Pegando o tempo que demorou
    elapsed_time = round(((time.time()) - start), 3)
    print(f"O tempo para a criação de todos os pokémons foi de {elapsed_time} segundos!")

# -> ->  -> -> -> -> -> ->  -> ->
# <- Função que lê os pokémons ->
# <- <-  <- <- <- <- <- <-  <- <-
def read_pokemons():
    start = time.time()
    all_pokemons = []
    
    file = open("data/pokemons.txt", "r")
    for line in file: # Pegando as informações do arquivo separadas por ", "
        index, name, typo, hp, strength, weight_kg, height_m, vel, weak, strong = line.split("|")

        new_pokemon = Pokemon(
            index = int(index),
            name = name,
            typo = typo,
            hp = int(hp),
            strength = int(strength),
            weight_kg = float(weight_kg),
            height_m = float(height_m),
            vel = int(vel),
            strong = strong,
            weak = weak
        )

        all_pokemons.append(new_pokemon) # Armazenando tudo numa lista bonitinha

    file.close() # Sempre bom fechar arquivo né

    elapsed_time = round(((time.time()) - start), 3)
    print(f"O tempo para a leitura de todos os pokémons foi de {elapsed_time} segundos!")
    # Pegando o tempo que demorou

    return all_pokemons # Retornando todos os pokémons salvos

# -> ->  -> -> -> -> -> ->  -> -> -> ->
# <- Função que gera os poke no menu ->
# <- <-  <- <- <- <- <- <-  <- <- <- <-
def menu_generate(qtd_pokemons):
    generate_pokemons(qtd_pokemons)
    clear()
    
    print(f"{qtd_pokemons} Pokémons foram gerados com sucesso.")
    input("Pressione ENTER para retornar ao menu.")