import sys

def add_two_num():
    try:
        num1 = int(sys.argv[1])
        num2 = int(sys.argv[2])
        num = num1 + num2
        print(num)
    except Exception as e:
         print("Unexpected error:", e)

def even_odd_find(**kwargs):
    try:
        for key,value in kwargs.items():
            if value % 2 == 0 :
                print(f"{value} is even")
            else :
                print(f"{value} is odd")    
    except {ValueError, IndexError,Exception} as e:
        print("Error is encountered",e)


if __name__ == "__main__":
    #add_two_num()
    even_odd_find(a=2,b=5,c=10)