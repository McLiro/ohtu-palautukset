import os
import secrets

from flask import Flask, flash, redirect, render_template, request, session, url_for

from web_game import discard_game, game_status, play_round, start_game


app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)


@app.get("/")
def index():
    game_id = session.get("game_id")
    game = game_status(game_id) if game_id else None
    if game is None:
        session.pop("game_id", None)

    return render_template("index.html", game=game, result=session.get("last_round"))


@app.post("/start")
def start():
    previous_game_id = session.get("game_id")
    if previous_game_id:
        discard_game(previous_game_id)

    try:
        session["game_id"] = start_game(request.form.get("mode", ""))
    except ValueError as error:
        flash(str(error))
        return redirect(url_for("index"))

    session.pop("last_round", None)
    return redirect(url_for("index"))


@app.post("/play")
def play():
    game_id = session.get("game_id")
    if not game_id:
        flash("Aloita ensin uusi peli.")
        return redirect(url_for("index"))

    try:
        result = play_round(
            game_id,
            request.form.get("first_move", ""),
            request.form.get("second_move"),
        )
    except (KeyError, ValueError) as error:
        flash(str(error))
        return redirect(url_for("index"))

    session["last_round"] = result
    return redirect(url_for("index"))


@app.post("/reset")
def reset():
    game_id = session.pop("game_id", None)
    if game_id:
        discard_game(game_id)
    session.pop("last_round", None)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run()