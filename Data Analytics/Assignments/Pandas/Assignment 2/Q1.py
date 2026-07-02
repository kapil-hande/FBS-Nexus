# 1. create DataFrame 
import pandas as pd 

data = {
    'Order ID':[1001,1002,1003,1004,1005,1006,1007,1008],
    'Customer':['Alice','Bob','Charlie','Alice','David','Charlie','Bob','Alice'],
    'Product':['Laptop','Phone','Chair','Table','Laptop','Phone','Chair','Phone'],
    'Category':['Electronics','Electronics','Furniture','Furniture','Electronics','Electronics','Furniture','Electronics'],
    'Quantity':[2,1,4,1,1,2,2,1],
    'Price':[800,500,100,250,800,500,100,500],
    'Total Sales':[1600,500,400,250,800,1000,200,500]
}

df = pd.DataFrame(data)
print(df)

# 2. add Discount Column (10%)
df['Discount'] = df['Total Sales'] * 0.10
print(df)

# 3. Add New Row
new_row = {
    'Order ID':1009,
    'Customer':'Eve',
    'Product':'Tablet',
    'Category':'Electronics',
    'Quantity':1,
    'Price':300,
    'Total Sales':300,
    'Discount':30
}

df.loc[len(df)] = new_row
print(df)

# 4. retrieve only Electronic records 
electronics = df[df['Category']=='Electronic']
print(electronics)

# 5. select Customer and Total Sales columns 
print(df[['Customer','Total Sales']])

# 6. Group by Customer and calculate total sales.
print(df.groupby('Customer')['Total Sales'].sum())

# 7. sort by Total Sales (Descending)
print(df.sort_values(by='Total Sales',ascending=False))

# 8. create Sales category column 
df['sales category'] = df['Total Sales'].apply(
    lambda x:'high' if x> 1000
    else 'Low'
) 
print(df)

# 9. Save dataFrame into CSV 
df.to_csv('Sales_data.csv',index=False)
print("File Saved Sucessfully")
