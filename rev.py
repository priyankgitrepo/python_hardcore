import sys

def rev_num (x: int) -> int:
    try:
        x = int(x)
        if x >= 0:
            rev = int(str(abs(x))[::-1])
        else : rev = int(str(abs(x))[::-1])*-1
        return rev    
    except (ValueError,TypeError,Exception) as e:
            print("ERROR is encountered:",e)        

if __name__ == "__main__":
     method_name = sys.argv[1]
     input = sys.argv[2]
     if method_name == "rev_num":
          print(rev_num(input))
     else: print("Method is missing")     