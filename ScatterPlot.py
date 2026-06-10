# used to find realationship btw variables

import matplotlib.pyplot as plt

# Example data (Height vs Weight)
height = [150, 160, 165, 170, 175, 180]
weight = [50, 55, 60, 65, 70, 80]

plt.scatter(height, weight)

plt.title("Height vs Weight Scatter Plot")
plt.xlabel("Height (cm)")
plt.ylabel("Weight (kg)")

plt.show()