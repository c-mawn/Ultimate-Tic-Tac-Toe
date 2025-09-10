class board:
    p1_mark = "x"
    p2_mark = "o"
    empty_mark = " "

    def __init__(self, size):
        self.size = size
        self.board = [[board.empty_mark for _ in range(size)] for _ in range(size)]
        self.current_player = board.p1_mark

    def mark(self, row, col):
        self.board[row][col] = self.current_player
        self.check_win()
        self.change_player()

    def change_player(self):
        if self.current_player == board.p1_mark:
            self.current_player == board.p2_mark
        else:
            self.current_player == board.p1_mark

    def check_win(self):
        self.check_row()
        self.check_col()
        self.check_diag()

    def check_row(self):
        pass

    def check_col(self):
        pass

    def check_diag(self):
        pass
