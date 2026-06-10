import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y = [10,20,25,35,45]

plt.figure(figsize=(6,4)) #figure size

plt.title("customized chart")
plt.xlabel("x-axis")
plt.ylabel("y-axis")

plt.plot(x,y,color='green',marker='o',linestyle='dashed',linewidth=2,markersize=12)# line chart
plt.show()# to disply chart in jupter notebook