print("                           PASSWORD GENERATOR                           ")
print(""" password must contains:
          1. special charactters 
          2. numbers from 0 to 1
          3. uppper case and lower case letters
      """)
passwlen=int(input("Enter length of password you want to create"))
passw=input("Enter your password")
if len(passw) >= passwlen:
    
    a=["!","@","*","%","#","$"]
    if any(item not in passw for item in a):
        print("fetched successfully")
        
        b=['0','1','2','3','4','5','6','7','8','9']
        if any(item not in passw for item in b):
            print("fetched successfully")
            
        
    
    print("successfully created password")
else:
    print("password must cantain ",passwlen,"digit")


