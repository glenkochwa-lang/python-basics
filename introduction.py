import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# 1. Create dummy data
# X = Years of Experience, y = Salary
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
y = np.array([45000, 50000, 60000, 80000, 110000, 150000, 190000, 230000, 260000, 300000])

# 2. Initialize the Model
# This is the "Engine" that handles the math for you
model = LinearRegression()

# 3. Train the Model
# The .fit() method finds the "Line of Best Fit" automatically
model.fit(X, y)

# 4. Make a Prediction
# Let's predict the salary for someone with 6.5 years of experience
years_experience = [[6.5]]
predicted_salary = model.predict(years_experience)

print(f"Predicted salary for 6.5 years of experience: ${predicted_salary[0]:,.2f}")

# 5. Visualize the "Line of Best Fit"
plt.scatter(X, y, color='blue', label='Actual Data')
plt.plot(X, model.predict(X), color='red', label='Regression Line')
plt.title('Experience vs Salary')
plt.xlabel('Years of Experience')
plt.ylabel('Salary')
plt.legend()
plt.show()
