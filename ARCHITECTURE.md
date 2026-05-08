# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Implementation Status

All modules are implemented and tested. See `src/` directory for source files.

## Module Structure

- src/board.py: 3x3 grid state, move validation, win detection
- src/game.py: turn management, player state, game loop coordination
- src/ui.py: terminal rendering, user input parsing for row/col selection
- main.py: entry point that orchestrates the game

## Interfaces

### Board (src/board.py)
- `Board` class with:
  - `__init__()`: Initialize empty 3x3 grid
  - `display()` -> str: Return formatted grid for UI
  - `is_valid(row, col) -> bool`: Check if move is valid
  - `apply_move(row, col, player) -> bool`: Place X or O, return success
  - `check_winner() -> str | None`: Return 'X', 'O', 'draw', or None
  - `is_full() -> bool`: Check if board is full

### Game (src/game.py)
- `Game` class with:
  - `__init__(board, ui)`: Inject dependencies
  - `start()`: Begin game loop
  - `current_player` -> str: Get current player ('X' or 'O')
  - `switch_turn()`: Toggle between players
  - `check_game_over() -> str | None`: Check win/draw condition, returns result
  - `get_player_move() -> tuple[int, int]`: Get validated move from UI

### UI (src/ui.py)
- `display_welcome()` -> None: Print game introduction
- `display_board(board_state)` -> None: Show current grid
- `get_move_input(player) -> tuple[int, int]`: Prompt for row and column
- `display_winner(winner) -> None`: Announce result
- `display_draw() -> None`: Announce tie game

## Shared Data Structures

- `Position`: tuple[int, int] - (row, col) for moves (0-indexed: 0-2)
- `Player`: str - 'X' or 'O'
- `BoardState`: list[list[str | None]] - 3x3 grid with 'X', 'O', or None

## External Dependencies

- No external libraries required (pure Python standard library)
