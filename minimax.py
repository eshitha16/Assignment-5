# minimax.py

class Node:
    def __init__(self, value=None, children=None):
        self.value = value
        self.children = children if children else []


def minimax(node, maximizing):
    # Leaf node
    if not node.children:
        return node.value

    if maximizing:
        best = float('-inf')
        for child in node.children:
            best = max(best, minimax(child, False))
        return best
    else:
        best = float('inf')
        for child in node.children:
            best = min(best, minimax(child, True))
        return best


# Test Case
if __name__ == "__main__":
    root = Node(children=[
        Node(children=[Node(3), Node(5)]),
        Node(children=[Node(2), Node(9)])
    ])

    result = minimax(root, True)
    print("Optimal Value:", result)