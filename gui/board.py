import tkinter as tk

class Board:
    def __init__(self, master, N=8):
        self.master = master
        self.N = N
        self.labels = [[None for _ in range(N)] for _ in range(N)]
        self.draw_board()

    def draw_board(self):
        B = ["a","b","c","d","e","f","g","h"]
        for i in range(self.N):
            for j in range(self.N):
                color = "#a7dcfa" if (i - j) % 2 == 0 else "#416072"
                lbl = tk.Label(self.master, width=9, height=4, bg=color, relief="flat", bd=0)
                lbl.grid(row=i+1, column=j+1)
                self.labels[i][j] = None

    def replace(self, row, col, X):
        if self.labels[row][col]:
            self.labels[row][col].destroy()
        bg_color = "#a7dcfa" if (row - col) % 2 == 0 else "#416072"
        lbl = tk.Label(self.master, text=X, font=("Arial",18,"bold"),
                       fg="black", bg=bg_color, width=4, height=2, relief="ridge", bd=1)
        lbl.grid(row=row+1, column=col+1)
        self.labels[row][col] = lbl
