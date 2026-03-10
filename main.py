import matplotlib.pyplot as plt
x = [1,2,3,4,5]
y= [10,20,30,40,50]


plt.plot(x, y)
plt.savefig("file1.jpg")
plt.show()

plt.plot(x,y)
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.savefig("file2.jpg")
plt.show()

plt.plot(x,y)
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.title("Sales Graph")
plt.savefig("file3.jpg")
plt.show()

plt.plot(x,y,color="Red",linestyle="-",linewidth=2,marker="*",markersize=8)
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.title("Sales Graph")
plt.savefig("file4.jpg")
plt.show()

plt.plot(x,y,color="Red",linestyle="-",linewidth=2,marker="*",markersize=8)
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.title("Sales Graph")
plt.legend(["January"])
plt.grid(True)
plt.savefig("file5.png")
plt.show()

x = [1,2,3,4,5]
y1= [10,20,30,40,50]
y2= [5,15,25,35,45]

plt.plot(x,y1,color="Red",linestyle="-",linewidth=2,marker="*",markersize=8)
plt.plot(x,y2,color="Green",linestyle="-",linewidth=2,marker="o",markersize=8)
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.title("Sales Graph")
plt.legend(["January","February"])
plt.grid(True)
plt.savefig("file6.png")
plt.show()

plt.plot(x,y1,color="Red",linestyle="-",linewidth=2,marker="*",markersize=8)
plt.plot(x,y2,color="Green",linestyle="-",linewidth=2,marker="o",markersize=8)
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.title("Sales Graph")
plt.annotate(
    "Highest Sales",
    xy=(5,50),
    xytext=(3,50),
    arrowprops=dict(facecolor="black")
)
plt.legend(["January","February"])
plt.grid(True)
plt.savefig("file7.png")
plt.show()

plt.figure(figsize=(6,3),dpi=100)
plt.plot(x,y1,color="Red",linestyle="-",linewidth=2,marker="*",markersize=8)
plt.plot(x,y2,color="Green",linestyle="-",linewidth=2,marker="o",markersize=8)
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.title("Sales Graph")
plt.annotate(
    "Highest Sales",
    xy=(5,50),
    xytext=(3,50),
    arrowprops=dict(facecolor="black")
)
plt.legend(["January","February"])
plt.grid(True)
plt.savefig("file8.png")
plt.show()



fig, ax = plt.subplots()
x = [1,2,3,4,5]
y = [10,20,30,40,50]

ax.plot(x, y)
ax.set_xlabel("X values")
ax.set_ylabel("Y values")
ax.set_title("Sample Plot")
plt.show()