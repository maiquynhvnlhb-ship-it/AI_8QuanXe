import tkinter as tk
from idlelib.colorizer import color_config

from gui.app import run_app

def choose_algo():
    def start(algo):
        root.destroy()
        run_app(algo, on_close=choose_algo)

    root = tk.Tk()
    root.title("Chọn thuật toán")

    tk.Label(root, text="Chọn thuật toán 8 Quân Xe", font=("Arial", 14, "bold")).pack(pady=10)
    root.geometry(f"1000x700+{(root.winfo_screenwidth() - 1000) // 2}+{(root.winfo_screenheight() - 700) // 2}")

    algos = [
        ("BFS", "bfs"),
        ("DFS", "dfs"),
        ("DLS", "dls"),
        ("Greedy", "greedy"),
        ("A*", "astar"),
        ("Hill Climbing", "hill_climbing"),
        ("Beam Search", "beam"),
        ("Genetic Algorithm", "genetic"),
        ("And-Or Search", "and_or"),
        ("Belief-State Search", "belief"),
    ]

    for name, algo in algos:
        tk.Button(root, text=name, font=("Arial", 12, "bold"),
                  command=lambda a=algo: start(a),
                  width=40, height=5, bg='#4CAF50').pack(pady=5)

    root.mainloop()

if __name__ == "__main__":
    choose_algo()
