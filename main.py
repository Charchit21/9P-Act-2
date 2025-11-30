class student:
    Grade = 10
    name = "Ashvin"
    def introduction(self):
        print("Hi I am a Student")

    def detail(self):
        print("Hi my name is ", self.name)
        print("I am in grade ", self.Grade)

ob = student()
ob.introduction()
ob.detail()

