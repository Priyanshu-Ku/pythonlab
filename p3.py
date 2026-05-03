def minimax(depth, node_index, is_maximizing, scores, height):
    # Base case: If we reach the leaf node
    if depth == height:
        return scores[node_index]
    if is_maximizing:
        return max(
            minimax(depth + 1, node_index * 2, False, scores, height),
            minimax(depth + 1, node_index * 2 + 1, False, scores, height)
        )
    else:
        return min(
            minimax(depth + 1, node_index * 2, True, scores, height),
            minimax(depth + 1, node_index * 2 + 1, True, scores, height)
        )

# Driver Code
import math
# Leaf node values (game outcomes)
scores = [-1,4,2,6,-3,-5,0,7]
# Calculate tree height
height = int(math.log2(len(scores)))
# Call minimax
optimal_value = minimax(0, 0, True, scores, height)
print("The optimal value is:", optimal_value)