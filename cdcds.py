def swapcase(s):
    result_str = ""  # Initialize an empty string to build the result
    for char_code in s: # Renamed 'i' to 'char_code' for clarity
        if 'a' <= char_code <= 'z':
            result_str += chr(ord(char_code) - 32)  # Convert to uppercase and append
        elif 'A' <= char_code <= 'Z':
            result_str += chr(ord(char_code) + 32)  # Convert to lowercase and append
        else:
            result_str += char_code # Append non-alphabetic characters as they are
    return result_str  # Return the final string

s = input()
output_string = swapcase(s)
print(output_string)