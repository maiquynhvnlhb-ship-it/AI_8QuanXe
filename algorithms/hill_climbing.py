from utils.heuristics import cost_place_rook

def hill_climbing(goal):
    """
    Hill Climbing cho 8 quân xe
    goal: [(row, col), ...] vị trí mục tiêu
    """
    # Khởi tạo trạng thái ban đầu: mỗi hàng 1 quân ở cột 0
    current = [(r, 0) for r in range(8)]
    h_curr = sum(cost_place_rook(current, c, goal) for r, c in current)
    steps = [(current[:], h_curr)]

    improved = True
    while improved:
        improved = False
        neighbors = []

        # thử di chuyển từng quân sang cột khác
        for r in range(8):
            c_now = current[r][1]
            for c in range(8):
                if c != c_now:
                    new_state = current[:]
                    new_state[r] = (r, c)
                    # heuristic = số quân đặt sai (hoặc cost_place_rook)
                    h_new = sum(cost_place_rook(new_state, cc, goal) for rr, cc in new_state)
                    neighbors.append((h_new, new_state))

        if not neighbors:
            break

        best_h, best_state = min(neighbors, key=lambda x: x[0])

        # nếu neighbor tốt hơn thì cập nhật
        if best_h < h_curr:
            current, h_curr = best_state, best_h
            steps.append((current[:], h_curr))
            improved = True

        if current == goal:
            steps.append((current[:], 0))
            break

    return steps
