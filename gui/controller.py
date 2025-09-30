class Controller:
    def __init__(self, board, steps):
        self.board = board
        self.steps = steps
        self.current_step = 0
        self.paused = False

    def move(self):
        if self.paused or self.current_step >= len(self.steps):
            return
        current, _ = self.steps[self.current_step]
        for r in range(8):
            for c in range(8):
                self.board.replace(r,c,"")
        for (r,c) in current:
            self.board.replace(r,c,"♜")
        self.current_step += 1
        self.board.master.after(500, self.move)

    def play(self):
        self.paused = False
        self.move()

    def pause(self):
        self.paused = True

    def restart(self):
        self.current_step = 0
        self.paused = False
        self.move()
