# Function Overriding

class Employee:
    def get_designation(self):
        print("designation = Employee")
        
class Teacher(Employee):
    def get_designation(self):
        print("designation = teacher")
                
                
t1 = Teacher()
t1.get_designation()                