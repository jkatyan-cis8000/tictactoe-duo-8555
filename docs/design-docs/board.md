# Board Module Design

## Overview

The `Board` class in `src/board.py` manages the 3x3 tic-tac-toe grid state, validates moves, and detects win/draw conditions.

## Implementation Details

### Grid Structure

The board uses a 2D list `list[list[str | None]]` to represent the 3x3 grid:
- Each cell contains `'X'`, `'O'`, or `None` (empty)
- Indexing is 0-based: rows and columns range from 0 to 2

### Methods

#### `__init__()`
Initializes an empty 3x3 grid with all cells set to `None`.

#### `display() -> str`
Returns a formatted string representation of the board for terminal display:
```
 | |
-+-+-
 | |
-+-+-
 | |
```

Empty cells display as spaces. Row separators use `-+-+-` pattern.

#### `is_valid(row, col) -> bool`
Validates a move position:
- Checks row and column are in range [0, 2]
- Verifies the target cell is empty (`None`)
- Returns `False` for occupied cells or out-of-bounds coordinates

#### `apply_move(row, col, player) -> bool`
Attempts to place a player's mark:
- Calls `is_valid()` first to validate the move
- If valid, updates the grid and returns `True`
- If invalid, returns `False` without modifying the grid

#### `check_winner() -> str | None`
Scans all winning combinations:
1. **Rows**: Checks each row for three identical non-None values
2. **Columns**: Checks each column for three identical non-None values
3. **Diagonals**: Checks both diagonals (top-left to bottom-right, top-right to bottom-left)
- Returns the winning player (`'X'` or `'O'`) if a win is detected
- Returns `None` if no winner yet

#### `is_full() -> bool`
Checks if all 9 cells are occupied:
- Returns `True` if no `None` values remain
- Used to detect draw conditions when combined with `check_winner()`

## Win Detection Algorithm

The implementation checks 8 possible winning combinations:
- 3 rows
- 3 columns
- 2 diagonals

Each check verifies that three cells are equal and not `None`. The first match determines the winner.

## Draw Detection

A draw occurs when:
1. `is_full()` returns `True` (board is full)
2. `check_winner()` returns `None` (no winning line)

## Constraints

- No external dependencies (pure Python standard library)
- 0-indexed coordinates (0, 1, 2) matching standard list indexing
- Board is immutable during validation (no side effects on invalid moves)
