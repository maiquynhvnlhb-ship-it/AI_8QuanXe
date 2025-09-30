# algorithms/and_or.py

def goal_test(state, goal_cols):
    return state == tuple(goal_cols)


def actions(state, row):
    """Trả về các cột hợp lệ cho hàng row"""
    N = len(state)
    used_cols = {c for c in state[:row] if c != -1}
    return [c for c in range(N) if c not in used_cols]


def result(state, row, col):
    """Tạo trạng thái mới sau khi đặt quân ở (row, col)"""
    new_state = list(state)
    new_state[row] = col
    return tuple(new_state)


def OR_Search(state, goal_cols, path):
    """Nhánh OR: chọn một hành động để đi tiếp"""
    print(f"[OR] State: {state}, Path: {path}")

    if goal_test(state, goal_cols):
        print(f"✅ Goal đạt được: {state}")
        return []
    if state in path:
        print(f"⛔ Phát hiện lặp lại: {state}")
        return None
    if -1 not in state:  # đã điền hết
        return None

    row = state.index(-1)
    for a in actions(state, row):
        print(f"  → Thử đặt xe tại ({row}, {a})")
        s = result(state, row, a)
        plan = AND_Search([s], goal_cols, path + [state])
        if plan is not None:
            print(f"  ✔️ Thành công với ({row}, {a})")
            return [('move', (row, a), plan)]
        else:
            print(f"  ❌ Thất bại với ({row}, {a})")
    return None


def AND_Search(states, goal_cols, path):
    """Nhánh AND: phải thỏa mãn tất cả trạng thái con"""
    print(f"[AND] Xử lý {len(states)} trạng thái con: {states}")
    all_plans = []
    for s in states:
        plan = OR_Search(s, goal_cols, path)
        if plan is None:
            print(f"  ❌ Một nhánh thất bại: {s}")
            return None
        all_plans.append(plan)
    return all_plans


# ================== Wrapper cho GUI ==================
def and_or_search(goal):
    """
    goal: list cột (goal_cols) hoặc list tuple (row, col)
    """
    # Nếu goal là list tuple thì chỉ lấy cột
    if goal and isinstance(goal[0], tuple):
        goal_cols = [c for r, c in goal]
    else:
        goal_cols = goal

    init_state = tuple(-1 for _ in range(8))
    print(f"Bắt đầu AND–OR Search với goal {goal_cols}")
    plan = OR_Search(init_state, goal_cols, [])

    xe = [-1] * 8

    def extract_steps(plan):
        steps = []
        if not plan:
            return []
        if isinstance(plan, list):
            for p in plan:
                steps.extend(extract_steps(p))
        elif isinstance(plan, tuple) and plan[0] == 'move':
            row, col = plan[1]
            xe[row] = col
            current_positions = [(r, c) for r, c in enumerate(xe) if c != -1]
            steps.append((current_positions, len(current_positions)))
            steps.extend(extract_steps(plan[2]))
        return steps

    all_logs = extract_steps(plan)
    all_logs = [s for s in all_logs if isinstance(s, tuple) and len(s) == 2]

    return all_logs, plan
