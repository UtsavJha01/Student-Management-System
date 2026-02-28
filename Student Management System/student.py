class Student:
    def __init__(self, reg_no, name, age, course): 
        self.reg_no = reg_no
        self.name = name
        self.age = age
        self.course = course

    def to_string(self): 
        return f"{self.reg_no},{self.name},{self.age},{self.course}\n"
    
    @staticmethod
    
    def from_string(data_str):
        reg_no, name, age, course = data_str.strip().split(",")
        return Student(reg_no, name, age, course)