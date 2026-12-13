def replacenum (var_string: str) -> str:
    try:
        #var_string = "a1B2C4F3H3"
        a = list(var_string)
        for i in range (1,len(a),2):
            a[i] = (int(ord(a[i-1]))+int(a[i]))
            a[i] = chr(a[i])
            #print(a[i])
        print(a)
        return(''.join(a))    

    except Exception as e:
        print("Error is encountered", e)

def palindrome (input:str) -> str:
    try:
        #a = list(input)
        rev = ""
        for i in input:
            rev = input[ ::-1]
            print(type(input))
        if rev == input:
            print("Palindrome")
        else:
            print ("Not a palindrome")        
    except Exception as e:
        print("Encountered an error",e)

if __name__ == "__main__":
    import sys
    #result = replacenum(sys.argv[1])
    method_name = sys.argv[1]
    input = sys.argv[2]
    if method_name == "replacenum":
        print(replacenum(input))
    elif method_name == "palindrome":
        print(palindrome(input))    

    #print(result)

