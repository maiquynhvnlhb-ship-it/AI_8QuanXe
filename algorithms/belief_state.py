import itertools, random
from utils.heuristics import heuristic

N = 8

def initial_belief_states(sample_size=200):
    all_states = list(itertools.permutations(range(N)))
    return random.sample(all_states, min(sample_size, len(all_states)))

def successors(state, goal):
    neighs = []
    for r in range(N):
        c_now = state[r]
        for c in range(N):
            if c != c_now:
                lst = list(state)
                lst[r] = c
                neighs.append(((r, c), tuple(lst)))
    neighs.sort(key=lambda ac: heuristic(ac[1], goal))
    return neighs

def greedy_belief_search(belief_states, goal, max_steps=200):
    steps, plan = [], []
    step = 0
    while belief_states and step < max_steps:
        best_state = min(belief_states, key=lambda s: heuristic(s, goal))
        steps.append(([(r, best_state[r]) for r in range(N)], heuristic(best_state, goal)))
        if best_state == goal:
            return steps, plan
        actions = successors(best_state, goal)
        if not actions: break
        best_action, _ = actions[0]
        plan.append(('move', best_action))
        new_belief = []
        for state in belief_states:
            for action, next_state in successors(state, goal):
                if action == best_action:
                    new_belief.append(next_state)
        belief_states = new_belief
        step += 1
    return steps, plan
