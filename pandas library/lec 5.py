import pandas as pd
import numpy as np
data=pd.read_excel('data3.xlsx')
print(data)
#add coolumn through a value
gender=['male','male','male','male','male','male','male','male','male','male','male','male','male','male','male','male','male','male','male']
data['gender']=gender
print(data)
data['numbers']=[22]*len(data)
print(data)
#add no value to column means an empty column
data['no value col']=[np.nan]*len(data)
print(data)
#add column through insert function
data.insert(1,'add col',[2]*len(data))#insert(postion whwere you want to add column mean its index value,column name,value to be stored in that col)
print(data)
#add column through insert function but it create a new dataframe and add column in this
data2=data.assign(hello=[2233]*len(data))# assign(colname=col values to store)
print(data2)
# remove column
print(data2.drop('gender',axis=1))#for temporary delete

data2.drop('gender',axis=1,inplace=True)#for permanent delete col
print(data2)
#to delete row
data2.drop(3,axis=0,inplace=True)
print(data2)
#grab row method 1 -location
print(data2.loc[1])
#grab row method 2 - ilocation
print(data2.iloc[2])
#print row and coolumn
print(data2.loc[[1],["type"]])
#print muliple row and column
print(data2.loc[[1,2,4],["type","Breed"]])