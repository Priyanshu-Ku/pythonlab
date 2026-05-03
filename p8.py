import numpy as np
# Input and output for AND gate
x = np.array([[0, 0], [0, 1], [1, 0], [1, 1]]) # Input
y = np.array([0, 0, 0, 1]) # Output (target) with table
# Initialize weights, bias, learning rate, and iteration counters
weights = np.array([0, 0], dtype=float) # Initial weights, explicitly set to float
bias = 0.0 # Initial bias, explicitly set to float
learning_rate = 0.1 # Learning rate
iterations = 0
max_iterations = 100 # Maximum number of iterations
# Perceptron training function
def perceptron(x, y, weights, bias, learning_rate, max_iterations):
    global iterations
    while iterations < max_iterations:
        error_count = 0
        for i in range(len(x)):
            # Calculate activation
            activation = np.dot(x[i], weights) + bias
            # Determine output
            output = 1 if activation >= 0 else 0
            # Update weights and bias if there's an error
            if output != y[i]:
                error_count += 1
                weights += learning_rate * (y[i] - output) * x[i]
                bias += learning_rate * (y[i] - output)
        iterations += 1
        # Stop if there are no errors
        if error_count == 0:
            break
    return weights, bias, iterations
# Train the perceptron
weights, bias, iterations = perceptron(x, y, weights, bias, learning_rate,
max_iterations)
# Print the final weights, bias, and number of iterations
print("Final weights:", weights)
print("Final bias:", bias)
print("Number of iterations to converge:", iterations)
# Test the perceptron
def test_perceptron(x, weights, bias):
    predictions = []
    for i in range(len(x)):
        # Calculate activation
        activation = np.dot(x[i], weights) + bias
        # Determine output
        output = 1 if activation >= 0 else 0
        predictions.append(output)
    return predictions
# Predict the output for the AND gate inputs
predictions = test_perceptron(x, weights, bias)
print("Predictions for the AND gate:", predictions)