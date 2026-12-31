import argparse

def add_input(a: int, b: int) -> int:
    return a + b

parser = argparse.ArgumentParser(description="Add two numbers")

parser.add_argument("--a", type=int, required=True, help="First number")
parser.add_argument("--b", type=int, required=True, help="Second number")

args = parser.parse_args()

result = add_input(args.a, args.b)

print(f"Sum is: {result}")