def add_num_from_lines():
    try: 
        num = map(int,input("Intergers from line: ").split())
        print(type(num))
        return sum(num)
    except Exception as e:
        print("Something went wrong",e)


total = add_num_from_lines()
print(f"{total}")    