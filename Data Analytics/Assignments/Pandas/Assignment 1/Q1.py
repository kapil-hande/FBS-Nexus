# 1. google play store dataset
import pandas as pd 
import numpy as np

#a. Display first 5 records 
df = pd.read_csv('D:\FBS\Data Analytics\Assignments\Pandas\Assignment 1\googleplaystore.csv')
print(df.head())

#b. display category with higest number of apps registered
print(df['Category'].value_counts().head(1))
#OR
print(print(df['Category'].mode()[0]))

#c. average rating for all apps
df['Rating'] = pd.to_numeric(df['Rating'],errors='coerce')
print("Average Rating =",df['Rating'].mean())

#d. total number of apps supporting android version 2.3 and up 
apps = df[df['Android Ver'] == '2.3 and up']
print("Total Apps=",apps.shape[0])

#e . fill missing values in Rating column with mean
mean_rating = df['Rating'].mean()
df['Rating'].fillna(mean_rating,inplace=True)

print("sum is: ",df['Rating'].isnull().sum())

