class fact_calc():
    def __init__(self,num):
        self.num = num
    def factorial_formula(self,num):
        if num == 0 or num == 1:
            return 1    
        return self.factorial_formula(num - 1) * num


    def factorial_formula_self(self):
            if self.num == 0 or self.num == 1:
                return 1
            input = self.num
            self.num -= 1    
            return self.factorial_formula_self() * input


number_1 = fact_calc(5)
number = fact_calc(4)
print(number_1.factorial_formula(number_1.num))    
print(number_1.factorial_formula_self())    
print(fact_calc.factorial_formula_self(number))    