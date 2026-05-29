# mcts.py

import math
import random


class Node:

    def __init__(self, state, parent=None):
        self.state = state
        self.parent = parent
        self.children = []

        self.visits = 0
        self.wins = 0


def uct_value(node):

    if node.visits == 0:
        return float("inf")

    exploitation = node.wins / node.visits

    exploration = math.sqrt(
        math.log(node.parent.visits) / node.visits
    )

    return exploitation + 1.41 * exploration


# Phase 1 : Selection
def select(node):

    while len(node.children) > 0:
        node = max(node.children, key=uct_value)

    return node


# Phase 2 : Expansion
def expand(node):

    for move in [1, 2]:

        child_state = node.state + move

        child = Node(
            child_state,
            parent=node
        )

        node.children.append(child)

    return random.choice(node.children)


# Phase 3 : Simulation (Rollout)
def simulate(node):

    return random.choice([0, 1])


# Phase 4 : Backpropagation
def backpropagate(node, result):

    while node is not None:

        node.visits += 1
        node.wins += result

        node = node.parent


def monte_carlo_tree_search(root, iterations):

    for _ in range(iterations):

        node = select(root)

        if node.visits > 0:
            node = expand(node)

        result = simulate(node)

        backpropagate(node, result)

    best_child = max(
        root.children,
        key=lambda child: child.visits
    )

    return best_child


# Test Case

root = Node(0)

best = monte_carlo_tree_search(
    root,
    iterations=1000
)

print("Best Child State:", best.state)
print("Visits:", best.visits)
print("Wins:", best.wins)

print("\nStatistics")

for child in root.children:
    print(
        "State:",
        child.state,
        "Visits:",
        child.visits,
        "Wins:",
        child.wins
    )