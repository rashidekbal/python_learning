class Course:
 
    def __init__(self,course,branch,fee):
        self.course=course
        self.branch=branch
        self.__fee=fee
    def getFee(self):
        return self.__fee
        
class Student(Course):
    studentCount=0
    def __init__(self,name,year,course,branch,fee):
        self.name=name
        self.year=year
        super().__init__(course,branch,fee)
        Student.studentCount+=1
    def printDetails(self):
        print(f"name=>{self.name} course =>{ self.course} branch=>{self.branch} year =>{self.year} fee=>{self.getFee()}")
    @staticmethod 
    def printInfo():
        print("this is a student class")

    


student1=Student("rashid","2nd","b-tech","cse",520000)

print(student1.printDetails())
print(Student.studentCount)
Student.printInfo()
print(student1.getFee())
#here i have inheritance 
#static variable
#private member function
#static methods