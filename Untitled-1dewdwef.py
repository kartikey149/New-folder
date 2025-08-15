# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
for i in range(n):
    print(("*"*i).rjust(n-1)  +"*" + ("*"*i).ljust(n+1))
a=2
for i in range(n+1):
    print(("*"*n).rjust(n*2-3)+("*"*n).rjust(n*2+3))
for i in range((n+1)//2):
    print(("*"*n*5).center(n*6))
for i in range(n+1):
    print(("*"*n).rjust(n*2-3)+("*"*n).rjust(n*2+3))
for i in range(n):
    print(("*"*(n-i-1)).rjust(n*2+7)  +"*" + ("*"*(n-i-1)).ljust(n*2+12))

