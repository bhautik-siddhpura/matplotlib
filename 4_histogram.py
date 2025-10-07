import matplotlib.pyplot as plt

# plt.hist(data , bins=1,2,.. , color='..' , edgecolor="..")
# BINS --> bo, of frequency column
x = [50,60,70,80,90,100,65,75,85,95]
plt.hist(x , bins=5, color="blue", edgecolor="black")
plt.title("...")
plt.xlabel("..")
plt.ylabel("..")
plt.legend()    

plt.show()