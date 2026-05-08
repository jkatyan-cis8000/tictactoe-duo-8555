def display_welcome() -> None:
    print("Welcome to Tic-Tac-Toe!")
    print("Players take turns placing marks on a 3x3 grid.")
    print("First to get 3 marks in a row (horizontal, vertical, or diagonal) wins.")
    print()


def display_board(board_state: list[list[str | None]]) -> None:
    print("\n  0 1 2")
    for row_idx, row in enumerate(board_state):
        row_str = f"{row_idx} "
        for cell in row:
            if cell is None:
                row_str += ". "
            else:
                row_str += f"{cell} "
        print(row_str.strip())
    print()


def get_move_input(player: str) -> tuple[int, int]:
    while True:
        try:
            user_input = input(f"Player {player}, enter your move (row col): ")
            parts = user_input.strip().split()
            if len(parts) != 2:
                raise ValueError("Please enter two numbers separated by a space.")
            row, col = int(parts[0]), int(parts[1])
            return (row, col)
        except ValueError as e:
            print(f"Invalid input: {e}. Please try again.")


def display_winner(winner: str) -> None:
    print(f"Player {winner} wins! Congratulations!")


def display_draw() -> None:
    print("It's a draw! The game is over.")
