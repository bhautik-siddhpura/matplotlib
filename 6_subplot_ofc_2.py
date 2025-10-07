import matplotlib.pyplot as plt

# fig, ax = plt.subplots(nrow , ncol , figsize=(wid , hig))
fig, ax = plt.subplots(1,2, figsize=(10,5))

x= [1,2,3,4]
y= [10,20,15,25]

ax[0].plot(x,y)
ax[0].set_title('line chart')


ax[1].bar(x,y)
ax[1].set_title('bar chart')


fig.suptitle("Details of Charts")

plt.tight_layout()


# plt.title("...")
# plt.xlabel("...")
# plt.ylabel("...")
# plt.legend()
# plt.grid(True)
plt.show()