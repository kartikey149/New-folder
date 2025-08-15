
# Example list and string
my_list = ['apple', 'banana', 'cherry']
my_string = "I love eating cherry and oranges."

# Check if an element from the list is not in the string
for element in my_list:
    if element not in my_string:
        print(f"'{element}' is NOT present in the string.")
    else:
        print(f"'{element}' is present in the string.")

