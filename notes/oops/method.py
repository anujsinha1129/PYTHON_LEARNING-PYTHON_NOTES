class student:
    def __init__(self, name, marks1,marks2,marks3):
        self.name=name
        self.total=marks1+marks2+marks3
    def average(self):
        self.avg=self.total/3
        print("average marks of",self.name,"is",self.avg)
s1=student("sachin", 90, 80, 70)
s1.average()