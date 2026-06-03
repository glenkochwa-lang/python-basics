import numpy as np
from scipy.optimize import minimize

# Define a simple function: f(x) = x^2 + 5x + 2
def objective_function(x):
    return x**2 + 5*x + 2

# Make an initial guess
initial_guess = 0.0

# Run the optimizer
result = minimize(objective_function, initial_guess)

print(f"The minimum occurs at x = {result.x[0]:.2f}")
print(f"The minimum value of the function is y = {result.fun:.2f}")