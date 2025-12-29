#Class is a blueprint of objects
#objects --> instance of class
#Constructor is a function which is used to create objects or initialise objects
#self parameter is storing the current instance of the class 
#Instance attribute has more priority than the class attribute 

class Students:
    PI=3.14
    def __init__(self,name,cgpa):
        self.name = name
        self.cgpa = cgpa
        self.PI = 3
        
    def get_cgpa(self):
        return self.cgpa    
        

stu1 = Students("Ash",9)
stu2 = Students("Win",10)        
stu3 = Students("Raj",9)        
print(stu1.get_cgpa())
print(stu1.PI)





# class Students:
#     subject ="Python"
#     college = "ABC"
#     year = "4th Year"
    
# stu1 = Students()
# stu2 = Students()
# print(stu1.subject,stu1.college,stu1.year)