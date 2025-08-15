

def split_and_join(line):
    # write your code here
    line=line.split(" ")
    a=''
    for item in line:
        a+=item
        print(item,end=" ")
    line="-".join(line)
    print()
    print(f"{line}\n")

if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)
