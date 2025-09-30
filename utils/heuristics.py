def heuristic(vt, goal):
    return sum(abs(c - gc) for (_, c), (_, gc) in zip(vt, goal))

def conflict_cost(vt):
    return sum(1 for i in range(len(vt)) for j in range(i+1, len(vt)) if vt[i][1] == vt[j][1])

def cost_place_rook(vt, new_col, goal):
    row = len(vt)
    new_state = vt + [(row, new_col)]
    return sum(abs(r - gr) + abs(c - gc) for (r, c), (gr, gc) in zip(new_state, goal))
