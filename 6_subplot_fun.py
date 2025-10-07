# SUBPLOT --> use to desscribrs multiple axes-plots in single figure(window)
# mul plots in one canvas

# plt.tight_layout() --> always use brfore plt.show()
import matplotlib.pyplot as plt

# plt.subplot(nrow , ncol , index)

x = [1,2,3,4]
y=[10,20,15,25]

plt.subplot(1,2,1)
# 1 row, 2 col, 1 idx
plt.plot(x,y)
plt.title("line chart")
# plt.grid(True)



plt.subplot(1,2,2)
# 1 row, 2 col, 2 idx
plt.bar(x,y)
plt.title("bar chart")

plt.tight_layout()
 
# plt.title("...")
# plt.xlabel("...")
# plt.ylabel("...")
# plt.legend()
# plt.grid(True)
plt.show()