import matplotlib.pyplot as plt

# plt.scatter(x,y,color="..",marker="..",label="..")

p = [1,2,3]
q = [10,20,30]
r = [20,30,40]

plt.scatter(p , q , color="red" , marker='o' , label="Class A")
plt.scatter(p , r , color="green" , marker='^' , label="Class B")


plt.title("...")
plt.xlabel("...")
plt.ylabel("...")
plt.legend()
plt.grid(True)
plt.show()