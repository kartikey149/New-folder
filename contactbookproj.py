def details():
    print("1. ADD Contact: ")
    print("2. VIEW Contact List: ")
    print("3. SEARCH Contact: ")
    print("4. DELETE Contact: ")
    print("5. UPDATE Contact: ")
    print("6. EXIT: ")
    print("-------------------------")
def addcontacts(contact):
    store_name=input("Enter your STORE NAME: ").strip()
    if not store_name:
        print("Store name cannot be empty. Contact not added.")
        return
    if store_name in contact:
        print(f" This {store_name} is already in Contact List.")
        return
    contact_no=input("Enter Contact No. :  ")
    email=input("Enter email address: ")
    address=input("Enter address: ")
    contact[store_name]={"phoneno":contact_no,
                         "email":email,
                         "address":address}
    print(f"-----------'{store_name}' is added Successfully to Contact Book... ------------")
def viewcontact(contact):
    store_name=input("Enter Store Name: ").strip()
    if not contact:
        print(f"There is no contact with this name '{store_name}'  ")
        return
    print("--------------------------------------------")
    for store_name,details in contact.items():
        print(f" Store name is {store_name}.")
        print(f" Contact No. is {details['phoneno']}")
        print(f" Email is : {details['email']}")
        print(f" Address is : {details['address']}")
    print("--------------------------------------------")
    return
def deletecont(contact):
    input_user=input("Enter contact you want to Delete: ")
    if not input_user:
        print(f"This Contact Doesn't Exist. But you can ADD this Contact..")
        return
    if input_user in contact:
        del contact[input_user]
        print(f"Contact '{input_user}' DELETED Successfully")
    print("------------------------------------")
    return
def updatecont(contact):
    
    if not contact:
        print(f"-----No Contacts To Update-----")
        return
    
    store_name=input("Enter store name to UPDATE: ")
    if store_name in contact:
        print(f"Current details for '{store_name}':")
        current_details = contact[store_name]
        print(f"  Phone: {current_details['phoneno']}")
        print(f"  Email: {current_details['email']}")
        print(f"  Address: {current_details['address']}")
        print("\nEnter new details (leave blank to keep current values): ")
        new_phone=input(f"Enter new phone no.{current_details["phoneno"]}: ").strip()
        new_email = input(f"  New Email Address ({current_details['email']}): ").strip()
        new_address = input(f"  New Address ({current_details['address']}): ").strip()
        
        if new_phone:
            contact[store_name]['phone_number'] = new_phone
        if new_email:
            contact[store_name]['email'] = new_email
        if new_address:
            contact[store_name]['address'] = new_address
            
        


        print(f"Contact '{store_name}' updated successfully!")
        
        
    else:
        print(f"Contact with Store Name '{store_name}' not found.")
def searchcont(contact):
    
    print("\n--- Search Contact ---")
    if not contact:
        print("No contacts to search.")
        return

    search_term = input("Enter name or phone number to search: ").strip().lower()
    found_contacts = {}

    for store_name, details in contact.items():
        if search_term in store_name.lower() or search_term in details['phoneno'].lower():
            found_contacts[store_name] = details

    if not found_contacts:
        print(f"No contacts found matching '{search_term}'.")
    else:
        print("\n--- Search Results ---")
        for store_name, details in found_contacts.items():
            print(f"\nStore Name: {store_name}")
            print(f"  Phone: {details['phoneno']}")
            print(f"  Email: {details['email']}")
            print(f"  Address: {details['address']}")
        print("----------------------")


    
    

def mainn():
    contact={}
    

    while True:
        details()
        a=int(input("What do you like to do: "))
        if a==1:
            addcontacts(contact)
        elif a==2:
            viewcontact(contact)
        elif a==3:
           searchcont(contact)
        elif a==4:
            deletecont(contact)
        elif a==5:
            updatecont(contact)
        elif a==6:
            print("-------------Exiting..------------")
            break
        else:
            print()
            print("----------------------------------")
            print("Invalid Choice. Select b/w (1-5): ")
            print("----------------------------------")
            print()
if __name__ == "__main__":

    mainn()



