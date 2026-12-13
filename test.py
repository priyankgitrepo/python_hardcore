def add_integers_from_line():
    # Read the line, split by spaces, convert each to an int, and sum them
    numbers = map(int, input("Enter integers separated by spaces: ").split())
    return sum(numbers)

# Example usage
#total = add_integers_from_line()
#print(f"Sum: {total}")


######
import sys

import sys

def add_numbers():
    try:
        if len(sys.argv) != 3:
            raise ValueError("Please pass exactly 2 numbers.")
        num1 = int(sys.argv[1])
        num2 = int(sys.argv[2])

        result = num1 + num2

        print("Sum of two numbers:", result)

    
    
    except ValueError:
        print("Error: Please enter valid numbers only.")

    #except IndexError:
    #    print("Error: Please provide two numbers.")

    except Exception as e:
        print("Unexpected error:", e)
    
    

if __name__ == "__main__":
    add_numbers()



#add_integers(5, 6)
# Example usage
