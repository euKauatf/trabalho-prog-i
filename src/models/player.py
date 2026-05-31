# src/models/player.py

class Player:
    def __init__(self, name: str, wins: int, looses: int, pokemon_id: int):
        self.name = name
        self.wins = wins
        self.looses = looses
        self.pokemon_id = pokemon_id