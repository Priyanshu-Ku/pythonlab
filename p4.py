INFINITY = float('inf')

def alpha_beta_pruning(node, depth, alpha, beta, maximizing_player):
    if depth == 0 or is_terminal(node):
        return evaluate(node)

    if maximizing_player:
        max_eval = -INFINITY
        for child in get_children(node):
            eval = alpha_beta_pruning(child, depth - 1, alpha, beta, False)
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval

    else:
        min_eval = INFINITY
        for child in get_children(node):
            eval = alpha_beta_pruning(child, depth - 1, alpha, beta, True)
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval


def is_terminal(node):
    return node.get('terminal', False)

def get_children(node):
    return node.get('children', [])

def evaluate(node):
    return node.get('value', 0)


if __name__ == "__main__":
    tree = {
        'children': [
            {'value': 3, 'terminal': True},
            {'value': 5, 'terminal': True},
            {
                'children': [
                    {'value': 6, 'terminal': True},
                    {'value': 9, 'terminal': True},
                ]
            },
            {'value': 1, 'terminal': True},
        ]
    }

    alpha = -INFINITY
    beta = INFINITY
    depth = 3

    result = alpha_beta_pruning(tree, depth, alpha, beta, True)
    print("Best value (Maximized):", result)