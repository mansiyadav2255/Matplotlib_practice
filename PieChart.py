import matplotlib.pyplot as plt

# whole collection data representation part to whole

categories = ['A','B','C','D','E']
sales = [10,20,35,45,55]

plt.pie(sales, labels = categories , autopct = '%1.1f%%')
plt.title("Pie chart example")
plt.show()
