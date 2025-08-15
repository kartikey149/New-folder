#contaktbook={name:[phoneno,email,address]}
contactbook={}
# name=input("enter name")
# phoneno=int(input("eneter no."))
# email=input("enter email")
# address=input("enter address")
while True:

    print("""select option what do you want to perform:
            1. Add Contact
            2. View Contact List
            3. Update Contact """)
    a=int(input("enter your choice: "))

        
    if a==1:
        name=input("enter name")
        phoneno=int(input("eneter no."))
        email=input("enter email")
        address=input("enter address")
        contactbook[name]=[phoneno,email,address]
        print("Contact Updated Successfully... ")

    elif a==2:
        print(contactbook)
    elif a==3:
        print(contactbook)
        
        print("""what dou you want to update:
            1. phoneno
            2. email
            3. address""")
        b=int(input("enter your choice: "))
        if b==1:
            
            newphoneno=int(input("enter new phoneno: "))
            contactbook.update({name:[newphoneno,email,address]})
            print(contactbook)
        elif b==2:
            newemail=input("enter new email: ")
            contactbook.update({name:[newemail]})
        elif b==3:
            newaddress=input("enter new address: ")
            contactbook.update({name:[newaddress]})
        else:
            print("Enter valid option")

    else:
        print("invalid option")
        break





