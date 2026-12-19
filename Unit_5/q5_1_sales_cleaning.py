# Name: Abhay Kumar Sahu | ERP No: RU-25-10035 | Unit: 5 | Question: 5.1

import pandas as pd
import numpy as np

data = {
    "Order_ID": [101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,101,102],
    "Date": pd.date_range("2026-01-01", periods=17).strftime("%Y-%m-%d").tolist(),
    "Region": ["East","West","North","South","East",None,"North","West","South","East","North","West","South","East","West","East","West"],
    "Category": ["Tech","Home","Tech","Food","Home","Tech","Food","Tech","Home","Food","Tech","Home","Food","Tech","Home","Tech","Home"],
    "Product": ["Phone","Lamp","Laptop","Tea","Chair","Tablet","Coffee","Mouse","Desk","Juice","Headset","Sofa","Snacks","Cable","Rug","Phone","Lamp"],
    "Units_Sold": [2,5,1,10,np.nan,3,8,4,2,12,6,1,15,9,3,2,5],
    "Unit_Price": [500,40,1000,10,120,300,15,25,250,8,60,700,5,12,90,500,40]
}
df = pd.DataFrame(data).drop_duplicates(subset=["Order_ID"])
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("First 5 via iloc:\n", df.iloc[:5])
print("\nTech > 500 via loc:\n", df.loc[(df["Category"] == "Tech") & (df["Total_Sales"] > 500)])
print("\nRegion Summary:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nCategory Summary:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df.describe())