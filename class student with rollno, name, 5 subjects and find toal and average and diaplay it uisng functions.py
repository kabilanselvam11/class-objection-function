class student:

    def studentdetails(self):
        self.rollno = int(input("Enter roll number:"))
        self.name = input("Enter student name:")

        self.sub1 = int(input("Enter subject 1 mark:"))
        self.sub2 = int(input("Enter subject 2 mark:"))
        self.sub3 = int(input("Enter subject 3 mark:"))
        self.sub4 = int(input("Enter subject 4 mark:"))
        self.sub5 = int(input("Enter subject 5 mark:"))

    def calculate(self):
        self.total = self.sub1 + self.sub2 + self.sub3 + self.sub4 + self.sub5
        self.average = self.total / 5

    def display(self):
        print("Roll Number:", self.rollno)
        print("Student Name:", self.name)
        print("Total Marks:", self.total)
        print("Average:", self.average)


s1 = student()
s2 = student()

s1.studentdetails()
s1.calculate()

s2.studentdetails()
s2.calculate()

s1.display()
s2.display()
