import pandas as pd
my_ser=[1,2,34,5]
pd_ser=pd.Series(my_ser)
print(pd_ser)
# for print specific value by indexing
print()
print()
print()
print(pd_ser[1])
print()
print()
# for providing index to series
a=["a","b","c","d"]
pd_ser=pd.Series(my_ser,a)
print(pd_ser)
pd_ser=pd.Series(my_ser,index=a)# we can use thi in our code
pd_ser=pd.Series(my_ser,["a","b","c","d"])
#getting values by index value
print(pd_ser['a'])
#key value using dictionary
b={"ka":12,
   "df":23,
   "ed":23}
dict=pd.Series(b)
print(dict)
print(dict["ka"])