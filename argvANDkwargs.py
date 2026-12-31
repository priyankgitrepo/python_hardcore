def emp_details(**kwargs):
    for key,value in kwargs.items():
        print(key,"",value)
    print(kwargs)

emp_details(name="Priyank",age="39",gender="Male")  

import sys
def add(*args):
    result = 0
    for num in args:
        result = num + result
   
    return result

print(add(1,2,3,4,5))

def add_input()-> int:
    a = int(sys.argv[1])
    b = int(sys.argv[2])

    c = a + b
    print(f"Here is the sum: {c}")
    return c
add_input()
#print(add_input(10, 20))


########################################################

import argparse

def add_input(a: int, b: int) -> int:
    return a + b

parser = argparse.ArgumentParser(description="Add two numbers")

parser.add_argument("--a", type=int, required=True, help="First number")
parser.add_argument("--b", type=int, required=True, help="Second number")

args = parser.parse_args()

result = add_input(args.a, args.b)

print(f"Sum is: {result}")





