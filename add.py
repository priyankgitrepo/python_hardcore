import sys

def add_two_num():
    try:
        num1 = int(sys.argv[1])
        num2 = int(sys.argv[2])
        num = num1 + num2
        print(num)
    except Exception as e:
         print("Unexpected error:", e)

if __name__ == "__main__":
    add_two_num()

