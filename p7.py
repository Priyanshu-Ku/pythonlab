class McCullochPittsNeuron:
    def __init__(self, weights, threshold):
        """ Initialize the neuron with given weights and threshold.
        :param weights: List of weights for the inputs.
        :param threshold: Threshold value for neuron activation."""
        self.weights = weights
        self.threshold = threshold
    def activate(self, inputs):
        """
        Compute the output of the neuron for the given inputs.
        :param inputs: List of binary inputs (0 or 1).
        :return: Output of the neuron (0 or 1).
        """
        # Compute the weighted sum
        weighted_sum = sum(w * i for w, i in zip(self.weights, inputs))
        # Activation based on threshold
        return 1 if weighted_sum >= self.threshold else 0
    
def AND_function(x1, x2):
    # AND gate using McCulloch-Pitts model
    weights = [1, 1] # Weights for inputs
    threshold = 2 # Threshold value for AND
    neuron = McCullochPittsNeuron(weights, threshold)
    return neuron.activate([x1, x2])
def OR_function(x1, x2):
    # OR gate using McCulloch-Pitts model
    weights = [1, 1] # Weights for inputs
    threshold = 1 # Threshold value for OR
    neuron = McCullochPittsNeuron(weights, threshold)
    return neuron.activate([x1, x2])
def XOR_function(x1, x2):
    # XOR cannot be implemented with a single-layer McCulloch-Pitts model,
    # so we'll use a multi-layer approach (two neurons)
    # First layer (OR and NAND)
    or_neuron = McCullochPittsNeuron([1, 1], 1) # OR
    nand_neuron = McCullochPittsNeuron([-2, -2], -1) # NAND
    # Second layer (AND)
    and_neuron = McCullochPittsNeuron([1, 1], 2) # AND
    # Compute the outputs from the first layer
    or_output = or_neuron.activate([x1, x2])
    nand_output = nand_neuron.activate([x1, x2])
    # Second layer to get final XOR output
    return and_neuron.activate([or_output, nand_output])
def AND_NOT_function(x1, x2):
    # AND-NOT gate using McCulloch-Pitts model (x1 AND NOT x2)
    weights = [1, -1] # Weights for inputs
    threshold = 1 # Threshold value for AND-NOT
    neuron = McCullochPittsNeuron(weights, threshold)
    return neuron.activate([x1, x2])
# Test cases
print("AND Function:")
print(f"AND(0, 0) = {AND_function(0, 0)}")
print(f"AND(0, 1) = {AND_function(0, 1)}")
print(f"AND(1, 0) = {AND_function(1, 0)}")
print(f"AND(1, 1) = {AND_function(1, 1)}\n")
print("OR Function:")
print(f"OR(0, 0) = {OR_function(0, 0)}")
print(f"OR(0, 1) = {OR_function(0, 1)}")
print(f"OR(1, 0) = {OR_function(1, 0)}")
print(f"OR(1, 1) = {OR_function(1, 1)}\n")
print("XOR Function:")
print(f"XOR(0, 0) = {XOR_function(0, 0)}")
print(f"XOR(0, 1) = {XOR_function(0, 1)}")
print(f"XOR(1, 0) = {XOR_function(1, 0)}")
print(f"XOR(1, 1) = {XOR_function(1, 1)}\n")
print("AND-NOT Function:")
print(f"AND-NOT(0, 0) = {AND_NOT_function(0, 0)}")
print(f"AND-NOT(0, 1) = {AND_NOT_function(0, 1)}")
print(f"AND-NOT(1, 0) = {AND_NOT_function(1, 0)}")
print(f"AND-NOT(1, 1) = {AND_NOT_function(1, 1)}")