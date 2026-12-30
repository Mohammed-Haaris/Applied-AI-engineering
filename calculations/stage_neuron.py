inputs = [0.2, 1.2, 5.0]

weights = [0.1, -0.5, 0.9]

bias = 0.2

z = sum(x * w for x, w in zip(inputs, weights)) + bias

output = max(0, z)

print("Calculated score(z):", z)
print("final Neuron decision:", output)

# Loss calculation
target = 2.0
loss = (output - target) ** 2

print("Expected Target:", target)
print("Loss (How much error):", loss)