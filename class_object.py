class Number:
    def check_even_odd(self, num):
        if num % 2 == 0:
            print(num, "is Even")
        else:
            print(num, "is Odd")


obj = Number()
obj.check_even_odd(10)
obj.check_even_odd(7)