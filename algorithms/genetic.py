import random
from utils.heuristics import heuristic

def genetic_algorithm(goal, pop_size=100, generations=500, mutation_rate=0.2):
    def random_individual():
        return [(r, random.randint(0, 7)) for r in range(8)]

    def fitness(ind):
        return heuristic(ind, goal)

    def crossover(p1, p2):
        cut = random.randint(1, 7)
        return p1[:cut] + p2[cut:]

    def mutate(ind):
        r = random.randint(0, 7)
        c_new = random.randint(0, 7)
        ind[r] = (r, c_new)
        return ind

    population = [random_individual() for _ in range(pop_size)]
    steps = []

    for gen in range(generations):
        scored = [(ind, fitness(ind)) for ind in population]
        scored.sort(key=lambda x: x[1])
        best, best_fit = scored[0]
        steps.append((best[:], best_fit))

        if best == goal:
            break

        parents = [ind for ind, _ in scored[:pop_size // 2]]
        children = []
        while len(children) < pop_size:
            p1, p2 = random.sample(parents, 2)
            child = crossover(p1[:], p2[:])
            if random.random() < mutation_rate:
                child = mutate(child)
            children.append(child)
        population = children
    return steps
