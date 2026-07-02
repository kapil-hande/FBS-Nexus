# 2.Salaries Dataset 
import pandas as pd 
sal = pd.read_excel('D:\FBS\Data Analytics\Assignments\Pandas\Assignment 1\salaries.xlsx')

# a check head of dataframe
print(sal.head())

# b Number of entries and columns 
print("Rows: ",sal.shape[0])
print("columns: ",sal.shape[1])

# c Average base pay 
print("average base Pay =",sal['BasePay'].mean())

# d Highest amount of overtime pay
print("Higest Overtime Pay =",sal['OvertimePay'].max())

# e job title of joseph driscoll
print(sal[sal['EmployeeName'] == 'JOSEPH DRISCOLL']['JobTitle'])

# f how much does Joseph driscoll make (including benefits)
print(sal[sal['EmployeeName']=='JOSEPH DRISCOLL']['TotalPayBenefits'])

# g number of unique job titles 
print("unique job Titles =",sal['jobTitle'].nunique())

# top 5 common Jobs 
print(sal['jobTitle'].value_counts().head())
