# heuristic_alphabeta.py

class Node:
    def __init__(self, value=0):
        self.value = value
        self.children = []

    def add_child(self, child):
        self.children.append(child)


# Evaluation function
def evaluation(node):
    return node.value


def alpha_beta(node, depth, alpha, beta, maximizing_player):

    # Cutoff test
    if depth == 0 or len(node.children) == 0:
        return evaluation(node)

    if maximizing_player:

        best_value = float("-inf")

        for child in node.children:

            value = alpha_beta(
                child,
                depth - 1,
                alpha,
                beta,
                False
            )

            best_value = max(best_value, value)
            alpha = max(alpha, best_value)

            if beta <= alpha:
                break

        return best_value

    else:

        best_value = float("inf")

        for child in node.children:

            value = alpha_beta(
                child,
                depth - 1,
                alpha,
                beta,
                True
            )

            best_value = min(best_value, value)
            beta = min(beta, best_value)

            if beta <= alpha:
                break

        return best_value


# Test Case

root = Node()

left = Node()
left.add_child(Node(8))
left.add_child(Node(6))

right = Node()
right.add_child(Node(2))
right.add_child(Node(4))

root.add_child(left)
root.add_child(right)

result = alpha_beta(
    root,
    depth=2,
    alpha=float("-inf"),
    beta=float("inf"),
    maximizing_player=True
)

print("Best Heuristic Value:", result)