from collections import deque

def bfs(goal):
    def check(vt, col):
        row = len(vt)
        for r, c in vt:
            if c == col:
                return False
        return True

    queue = deque([[]])
    steps = []

    while queue:
        vt = queue.popleft()
        if len(vt) > 0:
            steps.append(vt[:])
        if len(vt) == 8 and [c for r, c in vt] == goal:
            return steps
        row = len(vt)
        if row < 8:
            for c in range(8):
                if check(vt, c):
                    queue.append(vt + [(row, c)])
    return steps
