class student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def display(self):
        print("Student Name is ",self.name)
        print("Student age is ",self.age)

student_1 = student("Priyank",30)
student_2 = student("Soumya",20)

student_1.display()
student_2.display()


class fact_calc:
    def __init__(self,num):
        self.num = num

    def factorial_formula(self,num:int = None) -> int:
        new_num:int = 0
        if num is None:
            num = self.num
        if num == 0 or num == 1:
            return 1
        
        
            
        new_num = num - 1
        #result = num * self.factorial_formula(num - 1)
        result = self.factorial_formula(new_num) * num 
        
        return result    


    def factorial_formula_self(self) -> int:
            
            if self.num == 0 or self.num == 1:
                return 1
             
            result = self.factorial_formula_self(self.num - 1) * self.num 
            
            return result    

number_1 = fact_calc(6)
print(number_1.factorial_formula_self())    

