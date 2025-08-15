if __name__ == '__main__':
    s = input()

# if "A"<=s<="Z" or "a"<=s<="z" or "0"<=s<="9":
#     print(s.isalnum())
# else:
#     print(s.isalnum())
# if "A"<=s<="Z" or "a"<=s<="z":
#     print(s.isalpha())
# else:
#     print(False)

if "0"<=s<="9":
    print(s.isdigit())
else:
    print(False)
# if "a"<=s<="z":
#     print(s.islower())
# else:
#     print(False)
# if "A"<=s<="Z":
#     print(s.isupper())
# else:
#     print(False)