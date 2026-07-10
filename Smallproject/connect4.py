import tkinter as tk

ROWS = 6
COLS = 7
CELL = 80

class ConnectFour:
    def __init__(self, root):
        self.root = root
        self.root.title("Connect Four")

        self.canvas = tk.Canvas(
            root,
            width=COLS * CELL,
            height=ROWS * CELL,
            bg="blue"
        )
        self.canvas.pack()

        self.restart_btn = tk.Button(
            root,
            text="Restart Game",
            font=("Arial", 14),
            command=self.restart
        )
        self.restart_btn.pack(pady=10)

        self.reset_game()

        self.canvas.bind("<Button-1>", self.handle_click)


    def reset_game(self):
        self.board = [[0]*COLS for _ in range(ROWS)]
        self.player = 1
        self.game_over = False
        self.draw_board()


    def restart(self):
        self.reset_game()


    def draw_board(self):
        self.canvas.delete("all")

        for r in range(ROWS):
            for c in range(COLS):
                x1 = c * CELL
                y1 = r * CELL
                x2 = x1 + CELL
                y2 = y1 + CELL

                color = "white"
                if self.board[r][c] == 1:
                    color = "red"
                elif self.board[r][c] == 2:
                    color = "yellow"

                self.canvas.create_oval(
                    x1+5, y1+5, x2-5, y2-5,
                    fill=color
                )


    def handle_click(self, event):
        if self.game_over:
            return

        col = event.x // CELL
        self.drop_disc(col)


    def drop_disc(self, col):
        for r in range(ROWS-1, -1, -1):
            if self.board[r][col] == 0:
                self.board[r][col] = self.player

                if self.check_win(r, col):
                    self.draw_board()
                    self.show_winner()
                    self.game_over = True
                    return

                self.player = 2 if self.player == 1 else 1
                self.draw_board()
                return


    def show_winner(self):
        winner = "Red 🔴" if self.player == 1 else "Yellow 🟡"

        self.canvas.create_rectangle(
            40, 200, COLS*CELL-40, 280,
            fill="black",
            outline="white",
            width=3
        )

        self.canvas.create_text(
            COLS*CELL/2, 240,
            text=f"{winner} Wins!",
            fill="white",
            font=("Arial", 32, "bold")
        )


    def check_win(self, row, col):
        return (
            self.count(row, col, 0, 1) >= 4 or
            self.count(row, col, 1, 0) >= 4 or
            self.count(row, col, 1, 1) >= 4 or
            self.count(row, col, 1, -1) >= 4
        )


    def count(self, r, c, dr, dc):
        player = self.board[r][c]
        total = 1

        i = 1
        while 0 <= r+i*dr < ROWS and 0 <= c+i*dc < COLS and \
              self.board[r+i*dr][c+i*dc] == player:
            total += 1
            i += 1

        i = 1
        while 0 <= r-i*dr < ROWS and 0 <= c-i*dc < COLS and \
              self.board[r-i*dr][c-i*dc] == player:
            total += 1
            i += 1

        return total


root = tk.Tk()
game = ConnectFour(root)
root.mainloop()