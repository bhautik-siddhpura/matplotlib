import matplotlib.pyplot as plt

# plt.scatter(x,y,color="..",marker="..",label="..")

plt.scatter([1,2,3] , [50,55,60] , color="blue" , label="class A")
plt.scatter([1,2,3] , [40,50,52] , color="orange" , label="class B")

plt.title("...")
plt.xlabel("...")
plt.ylabel("...")
plt.legend()
plt.grid(True)
plt.show()