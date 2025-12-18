
class student:
    name = ""
    number = 0
    dob = 0
    modules = []

    def printDetails(self):
        print(f"Name: {self.name}")
        print(f"Number: {self.number}")
        print(f"DOB: {self.dob}")
        print(f"modules: {self.modules}")


newStudent = student()
newStudent.name = "stephen"
newStudent.number = 1234567
newStudent.dob = "1984"
newStudent.modules = ["AES", "Maths", "Physics", "Programming"]

newStudent.printDetails()