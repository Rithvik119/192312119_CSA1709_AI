# Feed Forward Neural Network (one hidden layer, sigmoid activation)
# No external libraries required.

import math

def sigmoid(x):
    x = max(-500, min(500, x))
    return 1 / (1 + math.exp(-x))

# Inputs for the AND logic gate
training_data = [
    ([0, 0], 0),
    ([0, 1], 0),
    ([1, 0], 0),
    ([1, 1], 1)
]

# Two input neurons, two hidden neurons, one output neuron
w1 = [[0.5, -0.4], [0.3, 0.2]]
b1 = [0.1, -0.1]
w2 = [0.6, -0.5]
b2 = 0.1

def forward(inputs):
    hidden = [
        sigmoid(sum(inputs[i] * w1[i][j] for i in range(2)) + b1[j])
        for j in range(2)
    ]
    output = sigmoid(sum(hidden[j] * w2[j] for j in range(2)) + b2)
    return hidden, output

print("Feed Forward Neural Network Output:")
for inputs, target in training_data:
    hidden, output = forward(inputs)
    print(inputs, "->", round(output, 4), "(target:", target, ")")
