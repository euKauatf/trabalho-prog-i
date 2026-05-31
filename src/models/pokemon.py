# src/models/pokemon.py

# Classe Pokemon -> Nossa entidade principal
class Pokemon:
    def __init__(self, index: int, name: str, typo: list, hp: int, strength: int, vel: int, weight_kg: float, height_m: float, weak: list, strong: list):
        self.index = index
        self.name = name
        self.typo = typo
        self.hp = hp
        self.strength = strength
        self.vel = vel
        self.weight_kg = weight_kg
        self.height_m = height_m
        self.strong = strong
        self.weak = weak

# TIpos do pokémon (aleatório, não tá pegando pelo nome na API não)
pokemon_types = [
    {   
        "name": "Inseto",
        "weak": ["Fogo", "Voador", "Pedra"],
        "strong": ["Planta", "Psíquico", "Sombrio"]
    },

    {
        "name": "Sombrio",
        "weak": ["Lutador", "Fada"],
        "strong": ["Fantasma", "Psíquico"]
    },

    {
        "name": "Dragão",
        "weak": ["Gelo", "Dragão", "Fada"],
        "strong": ["Dragão"]
    },

    {
        "name": "Elétrico",
        "weak": ["Terrestre"],
        "strong": ["Voador"]
    },

    {
        "name": "Fada",
        "weak": ["Venenoso", "Aço"],
        "strong": ["Sombrio", "Dragão", "Lutador"]
    },

    {
        "name": "Lutador",
        "weak": ["Psíquico", "Voador", "Fada"],
        "strong": ["Normal", "Pedra", "Sombrio", "Gelo"]
    },

    {
        "name": "Fogo",
        "weak": ["Água", "Terrestre", "Pedra"],
        "strong": ["Inseto", "Planta", "Gelo", "Aço"]
    },

    {
        "name": "Voador",
        "weak": ["Elétrico", "Gelo", "Pedra"],
        "strong": ["Inseto", "Planta", "Lutador"]
    },

    {
        "name": "Fantasma",
        "weak": ["Fantasma", "Sombrio"],
        "strong": ["Fantasma", "Psíquico"]
    },

    {
        "name": "Planta",
        "weak": ["Fogo", "Gelo", "Inseto", "Voador"],
        "strong": ["Água", "Terrestre", "Pedra"]
    },

    {
        "name": "Terrestre",
        "weak": ["Água", "Planta", "Gelo"],
        "strong": ["Fogo", "Elétrico", "Pedra", "Aço"]
    },

    {
        "name": "Gelo",
        "weak": ["Fogo", "Lutador", "Pedra", "Aço"],
        "strong": ["Planta", "Terrestre", "Voador", "Dragão"]
    },

    {
        "name": "Normal",
        "weak": ["Lutador"],
        "strong": []
    },

    {
        "name": "Venenoso",
        "weak": ["Terrestre", "Psíquico"],
        "strong": ["Planta", "Fada"]
    },

    {
        "name": "Psíquico",
        "weak": ["Inseto", "Fantasma", "Sombrio"],
        "strong": ["Lutador", "Venenoso"]
    },

    {
        "name": "Pedra",
        "weak": ["Água", "Planta", "Lutador", "Terrestre"],
        "strong": ["Fogo", "Gelo", "Voador", "Inseto"]
    },

    {
        "name": "Aço",
        "weak": ["Fogo", "Lutador", "Terrestre"],
        "strong": ["Gelo", "Pedra", "Fada"]
    }
]