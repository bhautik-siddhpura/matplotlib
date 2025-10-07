import matplotlib.pyplot as plt

# plt.pie(val , label=".." , color=".." , autopct="%1.1f%%")
# %1.1f%%% --> 1 digit before decimal and 1 digit aftre the decimal

m = ['A', 'B', 'C', 'D']
n = [1000,1500,800,1200]

plt.pie(n , labels=m , autopct="%1.1f%%")
plt.title("...")
plt.legend()    

plt.show()