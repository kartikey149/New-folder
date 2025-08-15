#alphabet rangoli
size=int(input())
def print_rangoli(size):
    # your code goes here
    new=""
    
    for i in range(ord("a"),ord("z")+1):
        new+=(chr(i))
    print(new)




    
    for i in range(size):
        print((new[size-1:size-i-1:-1]).rjust(size)+ (new[size-1:size+i]).ljust(size))
print_rangoli(size)