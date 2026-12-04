from collections import deque

# 0 represents the blank tile
start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)
goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def neighbors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)
    result = []

    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            new_state = list(state)
            new_state[zero], new_state[j] = new_state[j], new_state[zero]
            result.append(tuple(new_state))

    return result

def solve(start_state, goal_state):
    queue = deque([start_state])
    parent = {start_state: None}

    while queue:
        state = queue.popleft()
        if state == goal_state:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1]

        for nxt in neighbors(state):
            if nxt not in parent:
                parent[nxt] = state
                queue.append(nxt)
    return None

path = solve(start, goal)
if path:
    print("Solution in", len(path) - 1, "moves:")
    for state in path:
        for i in range(0, 9, 3):
            print(state[i:i + 3])
        print()
else:
    print("No solution found.")
