# Unit: 4
# Question: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.random.seed(10)

# 30 days and 4 stores/cities = 120 values
data_1d = np.random.randint(100, 500, 120)
data = data_1d.reshape(30, 4)
weekly_view = data[:30].reshape(3, 10, 4)

print("1D Array:")
print(data_1d)
print("\n30 x 4 Matrix:")
print(data)
print("\n3 x 10 x 4 Weekly View:")
print(weekly_view)

print("\nRow-wise sum:", np.sum(data, axis=1))
print("Column-wise sum:", np.sum(data, axis=0))
print("Row-wise mean:", np.mean(data, axis=1))
print("Column-wise mean:", np.mean(data, axis=0))
print("Standard deviation:", np.std(data))
print("Highest value index:", np.argmax(data))

print("\nFirst week, all stores:")
print(weekly_view[0])
print("\nFirst 10 days, Store 1:")
print(data[:10, 0])

threshold = np.percentile(data, 90)
outliers = data[data > threshold]
print("\n90th percentile:", threshold)
print("Values above 90th percentile:", outliers)

# Broadcasting: calculate each store's percentage share per day.
row_totals = data.sum(axis=1, keepdims=True)
percentage_share = np.divide(data * 100, row_totals,
                             out=np.zeros_like(data, dtype=float),
                             where=row_totals != 0)
print("\nPercentage share matrix:")
print(np.round(percentage_share, 2))

# Replace selected invalid values with each column's median.
data_with_invalid = data.astype(float)
data_with_invalid[0, 0] = np.nan
data_with_invalid[5, 2] = np.nan
column_medians = np.nanmedian(data_with_invalid, axis=0)
rows, cols = np.where(np.isnan(data_with_invalid))
data_with_invalid[rows, cols] = column_medians[cols]
print("\nMatrix after replacing invalid values with column medians:")
print(data_with_invalid)