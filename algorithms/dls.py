def dls(goal, limit=8):
    def check(vt, col):
        for _, c in vt:
            if c == col:
                return False
        return True

    stack = [([], 0)]   # (state, depth)
    steps = []

    while stack:
        vt, depth = stack.pop()  # lấy trạng thái hiện tại
        if len(vt) > 0:
            steps.append(vt[:])

        # nếu đủ quân rồi thì kiểm tra goal
        if depth == limit:
            if [c for r, c in vt] == goal:
                return steps
            continue

        row = depth  # hàng hiện tại = độ sâu
        for c in range(7, -1, -1):  # duyệt ngược để giống DFS
            if check(vt, c):
                stack.append((vt + [(row, c)], depth + 1))

    return steps
