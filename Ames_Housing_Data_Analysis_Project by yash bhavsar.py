
# Ames Housing Data Analysis Project
# Author: Yash Bhavsar
# Objective: Analyze housing data to understand factors affecting house prices

# ===============================
# 1. Import Libraries
# ===============================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ===============================
# 2. Load Dataset
# ===============================
df = pd.read_csv('/mnt/data/e61a2152-3fbd-4fcb-ba6e-27549c988a85.csv')

# ===============================
# 3. Basic Data Inspection
# ===============================
print("Shape of dataset:", df.shape)
df.head()

# ===============================
# 4. Data Information
# ===============================
df.info()

# ===============================
# 5. Statistical Summary
# ===============================
df.describe()

# ===============================
# 6. Missing Value Analysis
# ===============================
missing = df.isnull().sum().sort_values(ascending=False)
missing[missing > 0]

# ===============================
# 7. Target Variable Distribution
# ===============================
plt.figure()
plt.hist(df['SalePrice'])
plt.title('Distribution of Sale Price')
plt.xlabel('Sale Price')
plt.ylabel('Frequency')
plt.show()

# ===============================
# 8. Correlation Analysis
# ===============================
corr = df.corr(numeric_only=True)
top_corr = corr['SalePrice'].sort_values(ascending=False).head(10)
top_corr

# ===============================
# 9. SalePrice vs Overall Quality
# ===============================
plt.figure()
sns.boxplot(x='OverallQual', y='SalePrice', data=df)
plt.title('SalePrice vs Overall Quality')
plt.show()

# ===============================
# 10. SalePrice vs Living Area
# ===============================
plt.figure()
plt.scatter(df['GrLivArea'], df['SalePrice'])
plt.xlabel('Above Ground Living Area')
plt.ylabel('Sale Price')
plt.title('Living Area vs Sale Price')
plt.show()

# ===============================
# 11. Neighborhood Analysis
# ===============================
neighborhood_price = df.groupby('Neighborhood')['SalePrice'].mean().sort_values(ascending=False)
neighborhood_price.head(10)

# ===============================
# 12. Feature Engineering
# ===============================
df['HouseAge'] = df['YrSold'] - df['YearBuilt']

# ===============================
# 13. Final Insights
# ===============================
print("Key Insights:")
print("- Overall quality and living area strongly influence house prices")
print("- Newer houses generally sell at higher prices")
print("- Location (Neighborhood) has a major impact on pricing")
