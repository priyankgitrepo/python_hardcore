def check_palin(input:str)->bool:
    if input == input[::-1]:
        print("Str is palindrome",True)
    else: print("Str is NOT palindrome",False)
check_palin("dad")


def rev_string(input:str)->str:
    result =[]
    output = input.split()
    for out in range(len(output)-1,-1,-1):
        result.append(output[out])
        result1 = " ".join(result)
    print("Here is the output:",result1)


#check_palin("dad")
rev_string("Python is easy to learn")