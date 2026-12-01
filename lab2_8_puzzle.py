import heapq

goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def manhattan(state):
    dist = 0
    for i, val in enumerate(state):
        if val != 0:
            goal_pos = val - 1
            dist += abs(i // 3 - goal_pos // 3) + abs(i % 3 - goal_pos % 3)
    return dist

def get_neighbors(state):
    neighbors = []
    idx = state.index(0)
    r, c = divmod(idx, 3)
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new_state = list(state)
            new_idx = nr * 3 + nc
            new_state[idx], new_state[new_idx] = new_state[new_idx], new_state[idx]
            neighbors.append(tuple(new_state))
    return neighbors

def solve_8_puzzle(start):
    heap = [(manhattan(start), 0, start, [])]
    visited = set()
    while heap:
        f, g, state, path = heapq.heappop(heap)
        if state == goal:
            return path + [state]
        if state in visited:
            continue
        visited.add(state)
        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                new_g = g + 1
                heapq.heappush(heap, (new_g + manhattan(neighbor), new_g, neighbor, path + [state]))
    return None

def print_state(state):
    for i in range(3):
        print(state[i*3:i*3+3])
    print()

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
solution = solve_8_puzzle(start)
if solution:
    print(f"Solved in {len(solution)-1} moves:")
    for s in solution:
        print_state(s)
else:
    print("No solution found.")
