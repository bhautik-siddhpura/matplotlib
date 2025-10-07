import matplotlib.pyplot as plt

months = [1,2,3,4]
sales = [1000,1500,1200,1800]
plt.plot(months, sales, color='blue', linestyle='--', linewidth=2, marker='o', label="sales of FY 2025 of QC 1")

plt.title("Details")

plt.xlabel("About Months")
plt.ylabel("About Sales")

plt.legend()
# plt.legend(loc="upper left", fontsize=10)
# plt.legend(loc="lower right" , fontsize=15)

plt.grid()
# plt.grid(color='gray' , linestyle=':' , linewidth=1)

# plt.xlim(2,4)
# plt.ylim(0,1500)

plt.xticks([1,2,3,4] , ['M1', 'M2', 'M3', 'M4'])
# replace as per req.
# plt.yticks()

plt.show()