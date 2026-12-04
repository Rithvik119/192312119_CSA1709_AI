# Minimax Algorithm for a simple game tree

# Each list represents a game-tree node.
# Numbers are the utility values at terminal nodes.
tree = [
    [3, 5],
    [2, 9]
]

def minimax(node, maximizing):
    if isinstance(node, int):
        return node

    values = [minimax(child, not maximizing) for child in node]
    return max(values) if maximizing else min(values)

best_value = minimax(tree, True)
print("Game Tree:", tree)
print("Best value using Minimax:", best_value)
