import matplotlib.pyplot as plt

import random
data = [random.randint(1,10) for _ in range (100)]

plt.hist(data, bins=10) # hisstogram is used for distribution analysis
plt.title("histogram")
plt.show()
