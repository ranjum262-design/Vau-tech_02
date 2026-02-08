import pandas as pd
import numpy as np 
df=pd.read_csv("data.csv")
print(df)
print("--Missing values--")
#Identify missing or incorrect values in the dataset.
print(df.isnull().sum())
#Replace or remove invalid data
df=df.dropna(subset=['Name'])
df=df.drop_duplicates()
df.loc[df['Age']>100,'Age']=30
df['Age'] = df['Age'].fillna(df['Age'].mean().astype(int).round(1))
df['City']=df['City'].fillna("Unknown")
df['Salary']=df['Salary'].fillna(df['Salary'].mean().astype(int).round(1))


print(df.isnull().sum())
print("--Cleaned Data --")
print(df)
df.to_csv('Cleaned Data.csv', index=False)






