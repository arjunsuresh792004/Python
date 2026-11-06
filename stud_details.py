class student:

    def __init__(self, rollno, name, course):
        self.rollno = rollno
        self.name = name
        self.course = course

    def display(self):
        print("rollno:", self.rollno)
        print("name:", self.name)
        print("course:", self.course)


stud1 = student(23, "shifa", "MCA")
stud1.display()
            
