import heapq
from utils.heuristics import conflict_cost, cost_place_rook

def astar(goal):
    pq = []
    heapq.heappush(pq, (0, 0, []))  # (f, g, state)
    visited = set()
    steps = []

    while pq:
        f, g, vt = heapq.heappop(pq)
        if tuple(vt) in visited:
            continue
        visited.add(tuple(vt))

        if vt:
            steps.append((vt[:], f))

        if vt == goal:
            return steps

        row = len(vt)
        if row < 8:
            for c in range(8):
                new_state = vt + [(row, c)]
                g_new = conflict_cost(new_state)
                h = cost_place_rook(vt, c, goal)
                f_new = g_new + h
                heapq.heappush(pq, (f_new, g_new, new_state))
    return steps
