# alphabeta.py

class Node:
    def __init__(self, value=None, children=None):
        self.value = value
        self.children = children if children else []


def alpha_beta(node, depth, alpha, beta, maximizing):
    if not node.children:
        return node.value

    if maximizing:
        value = float('-inf')

        for child in node.children:
            value = max(
                value,
                alpha_beta(child, depth + 1, alpha, beta, False)
            )

            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return value

    else:
        value = float('inf')

        for child in node.children:
            value = min(
                value,
                alpha_beta(child, depth + 1, alpha, beta, True)
            )

            beta = min(beta, value)

            if alpha >= beta:
                break

        return value


# Test Case
if __name__ == "__main__":
    root = Node(children=[
        Node(children=[Node(3), Node(5)]),
        Node(children=[Node(2), Node(9)])
    ])

    result = alpha_beta(
        root,
        0,
        float('-inf'),
        float('inf'),
        True
    )

    print("Optimal Value:", result)