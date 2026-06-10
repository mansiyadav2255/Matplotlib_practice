import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y1 = [10,20,25,35,45]
y2 = [20,30,35,45,55]

plt.plot(x,y1,label = 'sales 2025')
plt.plot(x,y2,label = 'sales 2026')



plt.title("YoY sales")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.legend()
plt.show()# to disply chart in jupter notebook