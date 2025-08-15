import pandas as pd
import numpy as np
from numpy.random import randn
a=[1,2,3,4]
b=pd.Series(a)
print(b)
index=[1,2,3,4]
b=pd.Series(a,index=index)
print(b)
print(b[2])
c=randn(5,6)
index=[1,2,3,4,5]
columns=[1,2,3,4,5,6]

frame=pd.DataFrame(c,index=index,columns=columns)

print(frame)
print(frame.loc[1:2,2:4])
excel=pd.read_excel("sample.xlsx")
print(excel)
print(excel.name)
print(excel.tail())
print(excel.tail(2))
print(excel.head())
print(excel.head(2))
print(excel.info())
print(excel.shape)
print(excel.ndim)
print(excel.dtypes)
print(excel.describe())
print(excel["age"].describe())
print(excel.iloc[:,2])
print(excel["phno."].value_counts())
print(excel.groupby("age").size())
print(excel.groupby('age').count())



