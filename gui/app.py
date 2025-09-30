import tkinter as tk
from gui.board import Board
from gui.controller import Controller
from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.dls import dls
from algorithms.greedy import greedy
from algorithms.astar import astar
from algorithms.hill_climbing import hill_climbing
from algorithms.beam_search import beam_search
from algorithms.and_or import and_or_search
from algorithms.genetic import genetic_algorithm
from algorithms.belief_state import initial_belief_states, greedy_belief_search

def run_app(algo="bfs", on_close=None):
    root = tk.Tk()
    root.title(f"8 Quân Xe - {algo.upper()}")
    root.geometry(f"1130x700+{(root.winfo_screenwidth() - 1130) // 2}+{(root.winfo_screenheight() - 700) // 2}")

    # ====== Cấu hình mục tiêu ======
    goal_cols = [0, 1, 2, 3, 5, 4, 7, 6]
    goal = [(r, goal_cols[r]) for r in range(8)]

    # ====== Bàn cờ trái (trạng thái hiện tại) ======
    frame_left = tk.Frame(root)
    frame_left.grid(row=0, column=0, padx=20, pady=20)
    tk.Label(frame_left, text="Trạng thái", font=("Arial", 14, "bold"), fg="blue").grid(row=0, column=0, columnspan=8)
    board = Board(frame_left)

    # ====== Bàn cờ phải (goal) ======
    frame_right = tk.Frame(root)
    frame_right.grid(row=0, column=1, padx=20, pady=20)
    tk.Label(frame_right, text="Mục tiêu", font=("Arial", 14, "bold"), fg="green").grid(row=0, column=0, columnspan=8)
    goal_board = Board(frame_right)
    for (r, c) in goal:
        goal_board.replace(r, c, "♜")

    # ====== Chạy thuật toán ======
    if algo == "bfs":
        steps = [(s, 0) for s in bfs(goal_cols)]
    elif algo == "dfs":
        steps = [(s, 0) for s in dfs(goal_cols)]
    elif algo == "dls":
        steps = [(s, 0) for s in dls(goal_cols,8)]
    elif algo == "greedy":
        steps = greedy(goal)
    elif algo == "astar":
        steps = astar(goal)
    elif algo == "hill_climbing":
        steps = hill_climbing(goal)
    elif algo == "beam":
        steps = beam_search(goal)
    elif algo == "genetic":
        steps = genetic_algorithm(goal)
    elif algo == "and_or":
        steps, _ = and_or_search(goal)
    elif algo == "belief":
        belief_states = initial_belief_states()
        steps, _ = greedy_belief_search(belief_states, tuple(goal_cols))

    else:
        raise ValueError("Thuật toán không hợp lệ")

    # ====== Controller ======
    ctrl = Controller(board, steps)

    # ====== Nút điều khiển ======
    control_frame = tk.Frame(root)
    control_frame.grid(row=1, column=0, columnspan=2, pady=15)

    tk.Button(control_frame, text="▶ Play", font=("Arial", 12, "bold"),
              command=ctrl.play, bg="#4CAF50", fg="white", width=12).grid(row=0, column=0, padx=10)

    tk.Button(control_frame, text="⏸ Pause", font=("Arial", 12, "bold"),
              command=ctrl.pause, bg="#FF9800", fg="white", width=12).grid(row=0, column=1, padx=10)

    tk.Button(control_frame, text="🔄 Restart", font=("Arial", 12, "bold"),
              command=ctrl.restart, bg="#F44336", fg="white", width=12).grid(row=0, column=2, padx=10)

    # ====== Khi đóng cửa sổ thì quay lại menu ======
    def handle_close():
        root.destroy()
        if on_close:
            on_close()

    root.protocol("WM_DELETE_WINDOW", handle_close)
    root.mainloop()
