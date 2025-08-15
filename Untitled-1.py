def count_substring(string, sub_string):
    a=''
    for i in string:
        if sub_string==i:
            print(count(i))
         
    return a

if __name__ == '__main__':
    string = input().strip()
    sub_string = input().strip()
    
    count = count_substring(string, sub_string)
    print(count)