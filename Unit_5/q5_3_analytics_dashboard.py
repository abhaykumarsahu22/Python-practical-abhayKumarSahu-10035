# Name: Abhay Kumar Sahu | ERP No: RU-25-10035 | Unit: 5 | Question: 5.3

import matplotlib.pyplot as plt
import numpy as np

m = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
rev = [12,15,14,18,22,25,24,28,30,32,35,40]
exp = [8,9,10,11,13,14,14,16,17,18,20,22]
ad = [1.5,2.0,1.8,2.5,3.0,3.2,3.1,3.8,4.0,4.2,4.8,5.5]
prof = [r - e for r, e in zip(rev, exp)]
cats = ["Electronics", "Apparel", "Home", "Grocery"]
ctot = [95, 62, 48, 70]
orders = np.random.normal(120, 30, 200)

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("Executive Business Analytics Dashboard", fontsize=15)

axes[0,0].plot(m, rev, marker="o", label="Revenue")
axes[0,0].plot(m, exp, marker="s", label="Expenses")
axes[0,0].set_title("Monthly Revenue vs Expenses")
axes[0,0].legend()
axes[0,0].grid(True, linestyle="--", alpha=0.5)

axes[0,1].scatter(ad, prof, color="teal")
axes[0,1].set_title("Ad Spend vs Profit")
axes[0,1].set_xlabel("Ad Spend")
axes[0,1].set_ylabel("Profit")
axes[0,1].grid(True, linestyle="--", alpha=0.5)

axes[1,0].bar(cats, ctot, color=["#4c72b0","#55a868","#c44e52","#8172b2"])
axes[1,0].set_title("Category-wise Sales")
axes[1,0].grid(axis="y", linestyle="--", alpha=0.5)

axes[1,1].hist(orders, bins=15, color="coral", edgecolor="black")
axes[1,1].set_title("Order Value Distribution")
axes[1,1].set_xlabel("Order Value")

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("dashboard.png", dpi=150)
plt.show()