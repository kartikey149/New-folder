string=input()
sub_string=input()
lenstr=len(string)
count=0
lensubstr=len(sub_string)
for i in range(lenstr-lensubstr+1):
    current=string[i:i+lensubstr]
    if current==sub_string:
        count+=1
print(count)

         

