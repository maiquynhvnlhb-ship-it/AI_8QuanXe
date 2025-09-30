def dfs(goal):
    def check(vt, col):
        row = len(vt)
        for r, c in vt:
            if c == col:
                return False
        return True

    stack = [[]]   # dùng stack thay vì queue
    steps = []

    while stack:
        vt = stack.pop()  # LIFO
        if len(vt) > 0:
            steps.append(vt[:])
        if len(vt) == 8 and [c for r, c in vt] == goal:
            return steps
        row = len(vt)
        if row < 8:
            for c in range(7,-1,-1):
                if check(vt, c):
                    stack.append(vt + [(row, c)])  # push vào stack
    return steps
