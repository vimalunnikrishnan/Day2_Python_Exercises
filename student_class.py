# Create a Student class
class Student:

    # Constructor
    def __init__(self, name, age, course, mark):
        self.name = name
        self.age = age
        self.course = course
        self.mark = mark

    # Display student details
    def display(self):
        print("\n------ Student Details ------")
        print("Name   :", self.name)
        print("Age    :", self.age)
        print("Course :", self.course)
        print("Mark   :", self.mark)

    # Check pass or fail
    def result(self):
        if self.mark >= 40:
            print("Result : Pass")
        else:
            print("Result : Fail")


# Create an object
student1 = Student("Vimal", 22, "BCA", 85)

# Call methods
student1.display()
student1.result()