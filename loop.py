import sys
def for_loop():
    try:
        for i in range (1,60):
            print(i)
    except Exception as e:
        print("Error is encountered", e)


def while_loop():
    try:
        i = 10
        print(i)
        while (i>=0):
            print(i)
            i=i-1
    except Exception as e:
        print("Error is encountered",e)


#for_loop()
#while_loop()

def if_else_loop():
    try:
        i = int(sys.argv[1])

    # Print input value and its data type
        print("Input value:", i)
        print("Input type:", type(i))

        if i % 2 == 0:
            print("Number is even")

        elif i % 2 != 0:
            print("Number is odd")

    except ValueError as e:
        print("Please enter a valid integer:", e)

    except IndexError:
        print("Please provide a number as command-line input.")

    except Exception as e:
        print("Error is encountered:", e)



if_else_loop()