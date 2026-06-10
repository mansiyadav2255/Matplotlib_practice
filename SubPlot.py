import matplotlib.pyplot as plt

# data - 1 - bar chart

categories = ['MON' ,'TUE','WED','THU','FRI']
sales = [10,20,55,35,45]

# data - 2 - scatter plot

y1= [ 10,20,25,35,45]
y2= [20,30,35,45,55]

plt.figure(figsize=(10,6))

#first plot- bar chart

plt.subplot(1,2,1) # row col postition
plt.bar(categories,sales)
plt.title('sales data - Bar chart')
plt.xlabel("week sales")
plt.ylabel("sales")

# second plot - scatter plot

plt.subplot(1,2,2) # row , col, position
plt.scatter(y1, y2)
plt.title('User example')  
plt.xlabel("user 1")
plt.ylabel("user 2")

plt.show()