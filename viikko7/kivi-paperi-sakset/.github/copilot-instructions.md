# Copilot instructions

## Project setup

- This is a **uv project**. Use uv and the checked-in `uv.lock`/`.python-version` rather than creating or updating a separate environment manually.
- The project requires Python 3.14.
- From the project root, prepare the environment with `uv sync`.
- Run the command-line game with `uv run python src/index.py`.

## Build, test, and lint

- There is no configured build step.
- No test framework or test dependencies are currently declared in `pyproject.toml`, and no test source files are currently tracked. Do not claim that a full or single-test command works until tests are added and the relevant runner is declared.
- No linter is configured.

## Architecture

- `src/index.py` is the executable entry point. It prints the Finnish menu, reads the user's choice, and terminates when `peli_tehdas.luo_peli` returns `None`.
- `src/peli_tehdas.py` is the game factory. It maps menu choices ending in `a`, `b`, or `c` to player-v-player, regular AI, or improved AI game classes.
- `src/kps_peli.py` owns the shared round loop and uses the template method pattern:
  - `pelaa()` reads the first player's move, obtains the second move, validates both moves, records the round, and prints state.
  - `_toisen_pelaajan_siirto()` is the subclass-specific second-player operation.
  - `_tulosta_toinen_siirto()` and `_siirron_jalkeen()` are hooks for UI output and AI state updates.
- `src/kps_pelaaja_vs_pelaaja.py` implements the second human player's input.
- `src/kps_tekoaly.py` and `src/kps_parempi_tekoaly.py` pair the shared AI game base with the regular and memory-based AI implementations.
- `src/tekoaly.py` and `src/tekoaly_parannettu.py` contain the AI state and move-selection behavior.
- `src/tuomari.py` owns scoring: first-player wins, second-player wins, and draws are tracked and printed.

## Repository-specific conventions

- Pre-existing code should be reused whenever possible.
- The game logic must not be altered or re-implemented in any way. This includes move validation, round-loop behavior, win/draw scoring, AI move choices, and memory behavior.
- Keep changes focused on the existing exercise structure: use the factory for game construction, the shared `KPSPeli`/`KPSPeliTekoaly` classes for round behavior, and the existing AI and scoring classes.
- Source modules use flat imports such as `from tuomari import Tuomari` and `from peli_tehdas import luo_peli`. Preserve this layout; launch and run modules from the project root through `src/index.py` or `uv run python`.
- Preserve the established Finnish public names and terminal text unless a change explicitly requires changing the interface.
- Valid moves are exactly `k`, `p`, and `s`. Invalid input stops the active game; menu input ends the program through the factory's `None` result.
