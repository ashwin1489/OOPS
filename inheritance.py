#Attribut in parent class which we want to give to sub class and keep it private as well then such attributes are kept protected 
# Attributes which we wanna keep private and don't wanna give to sub class are kept as private 

class Employee:
    start = "10am"
    end = "6pm"
    
    def change_time(self,new_end_time):
        self.end_time = new_end_time
    
class Teacher(Employee):
    def __init__(self,subject):
        self.subject = subject
        
        
class AdminStaff(Employee):
    def __init__(self,role):
        self.role = role        
        
        
staff1 = AdminStaff("manager")

print(staff1.role,staff1.start,staff1.end)
        
            