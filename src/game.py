class Game:
    def __init__(self, board, ui):
        self.board = board
        self.ui = ui
        self._current_player = 'X'

    def start(self):
        self.ui.display_welcome()
        while True:
            self.ui.display_board(self.board.display())
            row, col = self.get_player_move()
            self.board.apply_move(row, col, self._current_player)
            if self.check_game_over():
                break
            self.switch_turn()
        self.ui.display_board(self.board.display())

    @property
    def current_player(self) -> str:
        return self._current_player

    def switch_turn(self):
        self._current_player = 'O' if self._current_player == 'X' else 'X'

    def check_game_over(self) -> bool:
        winner = self.board.check_winner()
        if winner:
            self.ui.display_winner(winner)
            return True
        if self.board.is_full():
            self.ui.display_draw()
            return True
        return False

    def get_player_move(self) -> tuple[int, int]:
        while True:
            row, col = self.ui.get_move_input(self._current_player)
            if self.board.is_valid(row, col):
                return row, col
            self.ui.display_board(self.board.display())
            print("Invalid move. Try again.")
