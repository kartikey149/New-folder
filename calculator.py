
print("                                             CALCULATOR                                             ")

num1=int(input("Enter No. 1: "))
num2=int(input("Enter No. 2: "))

while True:
    print("""SELECT Arithmetic operation:
            Press 1. '+' ADDITION
            Press 2. '-' SUBTRACTION
            Press 3. '*' MULTIPLICATION 
            Press 4. '/' DIVIDE    """)
    choice=int(input("Select arithmetic operation: "))
    if choice == 1 :
        print("Sum is:",num1+num2)
        
    elif choice ==2:
        print("Difference is: ",num1-num2)
        
    elif choice ==3:
        print("Multiplication is: ",num1*num2)
        
    elif choice ==4:
        print("Divide is: ",num1/num2)
        break
    else:
        print('Please Enter valid choice... ')
        