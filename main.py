from src.board import Board
from src.game import Game
from src.ui import display_welcome, display_board, get_move_input, display_winner, display_draw


def main() -> None:
    board = Board()
    ui = type('UI', (), {
        'display_board': display_board,
        'get_move_input': get_move_input,
        'display_winner': display_winner,
        'display_draw': display_draw
    })()
    game = Game(board, ui)
    game.start()


if __name__ == "__main__":
    main()
