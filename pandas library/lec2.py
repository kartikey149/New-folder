import pandas as pd
import numpy as np
from numpy.random import randn
my_data=randn(4,3)# rows ,columns 
my_rows=["kart","kesa","sum0","kum"]
my_cols=["aja","sd","sds"]
data=pd.DataFrame(my_data,index=my_rows,columns=my_cols)
print(data)




data2 = pd.read_excel('data3.xlsx') # Adjust this path!
print(data2)
#to print data from csv 
# row
print(data2.loc[0])
print(data2.Breed)
#for multiple rows
print(data2.loc[[0,1]])#this means it show only 0th and 1st row if we write 8th them it will show 8th row like this [[0,1,4,5]]
#print first 5 rows
# print(data2.head())
# print(data2.head(9))#first 9 rows
# #last 5 rows
# print(data2.tail())
# print(data2.tail(8))
#prnt to get info 
print(data2.info())
print()
print()
print()
#get shapeof rows
print(data2.shape)
print()
print()
print()
#get dimension
print(data2.ndim)
#to get column daat types

print(data2.dtypes)
#to get statostics dara
print(data2.describe())
#print column and describe it
print(data2['Breed'].describe())
#select specific column using location
print(data2.iloc[:,1])
#count distinct values descending
print(data2['Breed'].value_counts())
#count distinct values in ascending
print(data2["Breed"].value_counts(ascending=True))
#breed bnames with nan
print(data2["Breed"].value_counts(dropna=False))
#get relative frequency - percentage
print(data2['score'].value_counts(normalize=True))
#get specific details 
print(data2['score'].value_counts()[3.02])
#count unique values - size
print(data2.groupby('FOOD COSTS PER YEAR').size())
#count unique values - count
print(data2.groupby('FOOD COSTS PER YEAR').count())
#get a count of all columns across all coulmns
# print(data2.apply(pd.value_counts()))