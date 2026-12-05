from dataclasses import dataclass
from uuid import uuid4

from peli_tehdas import luo_peli


MODES = {
    "pvp": ("a", "Kaksi pelaajaa"),
    "ai": ("b", "Tekoaly"),
    "improved": ("c", "Parempi tekoaly"),
}


@dataclass
class ActiveGame:
    mode: str
    name: str
    game: object


GAMES = {}


def start_game(mode):
    if mode not in MODES:
        raise ValueError("Valitse pelimuoto.")

    factory_choice, name = MODES[mode]
    game = luo_peli(factory_choice)
    game_id = uuid4().hex
    GAMES[game_id] = ActiveGame(mode, name, game)
    return game_id


def get_game(game_id):
    return GAMES.get(game_id)


def play_round(game_id, first_move, second_move=None):
    active_game = get_game(game_id)
    if active_game is None:
        raise KeyError("Peliä ei löytynyt. Aloita uusi peli.")

    if active_game.mode == "pvp":
        if second_move is None:
            raise ValueError("Valitse myös toisen pelaajan siirto.")
        return active_game.game.pelaa_kierros(first_move, second_move)

    return active_game.game.pelaa_kierros(first_move)


def game_status(game_id):
    active_game = get_game(game_id)
    if active_game is None:
        return None

    return {
        "mode": active_game.mode,
        "name": active_game.name,
        "score": active_game.game.pelitilanne(),
        "finished": active_game.game.peli_ohi,
    }


def discard_game(game_id):
    GAMES.pop(game_id, None)