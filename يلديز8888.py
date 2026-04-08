import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("tips")

print("1: structure")

print(df.info())
print(df.shape)
print(df.columns)
print(df.describe())


print("2: data issues")

print(df.isnull().sum())
print(df.duplicated().sum())


# Scatter Plot
sns.scatterplot(x="total_bill", y="tip", data=df)
plt.show()


# Box Plot
sns.boxplot(y="total_bill", data=df)
plt.show()


# Count Plot (Imbalance)
sns.countplot(x="time", data=df)
plt.show()


# Box Plot 
sns.boxplot(x="time", y="tip", data=df)
plt.show()
