class Board:
    def __init__(self):
        self.grid = [[None for _ in range(3)] for _ in range(3)]

    def display(self) -> str:
        rows = []
        for i, row in enumerate(self.grid):
            cells = []
            for cell in row:
                if cell is None:
                    cells.append(' ')
                else:
                    cells.append(cell)
            row_str = '|'.join(cells)
            rows.append(row_str)
            if i < 2:
                rows.append('-+-+-')
        return '\n'.join(rows)

    def is_valid(self, row: int, col: int) -> bool:
        if row < 0 or row > 2 or col < 0 or col > 2:
            return False
        return self.grid[row][col] is None

    def apply_move(self, row: int, col: int, player: str) -> bool:
        if not self.is_valid(row, col):
            return False
        self.grid[row][col] = player
        return True

    def check_winner(self) -> str | None:
        for i in range(3):
            if self.grid[i][0] is not None and self.grid[i][0] == self.grid[i][1] == self.grid[i][2]:
                return self.grid[i][0]
            if self.grid[0][i] is not None and self.grid[0][i] == self.grid[1][i] == self.grid[2][i]:
                return self.grid[0][i]
        if self.grid[0][0] is not None and self.grid[0][0] == self.grid[1][1] == self.grid[2][2]:
            return self.grid[0][0]
        if self.grid[0][2] is not None and self.grid[0][2] == self.grid[1][1] == self.grid[2][0]:
            return self.grid[0][2]
        return None

    def is_full(self) -> bool:
        for row in self.grid:
            for cell in row:
                if cell is None:
                    return False
        return True
