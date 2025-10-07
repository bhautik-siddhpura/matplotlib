import matplotlib.pyplot as plt

# plt.bar(x, height, color="..", linewidth=1,2,..., label="lab name")

m = ['A', 'B', 'C', 'D']
n = [1000,1500,800,1200]

plt.bar(m,n, color='blue', linewidth=5, label='Data of revenue')
# verticel data display
# plt.barh(m,n, color='blue', linewidth=5, label='Data of revenue')
# horz. data display

plt.title("...")
plt.xlabel("...")
plt.ylabel("...")
plt.legend()

plt.show()