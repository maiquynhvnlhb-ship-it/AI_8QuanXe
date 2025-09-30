import heapq
from utils.heuristics import cost_place_rook

def greedy(goal):
    pq = []
    heapq.heappush(pq, (0, []))  # (h, state)
    visited = set()
    steps = []

    while pq:
        h, vt = heapq.heappop(pq)
        if tuple(vt) in visited:
            continue
        visited.add(tuple(vt))

        if vt:
            steps.append((vt[:], h))

        if vt == goal:
            return steps

        row = len(vt)
        if row < 8:
            for c in range(8):
                new_state = vt + [(row, c)]
                h_new = cost_place_rook(vt, c, goal)  # chỉ dùng heuristic
                heapq.heappush(pq, (h_new, new_state))
    return steps
