# Name: Abhay Kumar Sahu | ERP No: RU-25_10035 | Unit: 4 | Question: 4.3

import numpy as np

np.random.seed(42)
arr = np.random.uniform(100, 500, 120)
mat = arr.reshape(30, 4)
wk = mat.reshape(3, 10, 4)

print("Store totals:", mat.sum(axis=0))
print("Store means:", mat.mean(axis=0))
print("Store std:", mat.std(axis=0))
print("Top store index per day (first 5):", mat.argmax(axis=1)[:5])
print("Week 1 Store 2:", wk[0, :, 1])

p90 = np.percentile(mat, 90)
outliers = mat[mat > p90]
print(f"90th percentile: {p90:.2f} | Outliers count: {len(outliers)}")

pct_share = (mat / mat.sum(axis=1, keepdims=True)) * 100
print("Day 1 share (%):", np.round(pct_share[0], 2))

m_nan = mat.copy()
m_nan[0, 1] = np.nan
med = np.nanmedian(m_nan[:, 1])
m_nan[np.isnan(m_nan)] = med
print("Imputed [0,1] with median:", round(m_nan[0, 1], 2))