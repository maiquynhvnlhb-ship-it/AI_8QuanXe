import random
from utils.heuristics import heuristic

def beam_search(goal, beam_width=5, max_steps=500):
    def random_start():
        return [(r, random.randint(0, 7)) for r in range(8)]

    def neighbors(state):
        for r in range(8):
            c_now = state[r][1]
            for c in range(8):
                if c != c_now:
                    new_state = state[:]
                    new_state[r] = (r, c)
                    yield new_state

    steps = []
    frontier = [random_start()]

    for step in range(max_steps):
        scored = [(s, heuristic(s, goal)) for s in frontier]
        scored.sort(key=lambda x: x[1])
        best, best_h = scored[0]
        steps.append((best[:], best_h))

        if best == goal:
            break

        all_candidates = [n for s in frontier for n in neighbors(s)]
        scored = [(s, heuristic(s, goal)) for s in all_candidates]
        scored.sort(key=lambda x: x[1])
        frontier = [s for s, _ in scored[:beam_width]]
    return steps
