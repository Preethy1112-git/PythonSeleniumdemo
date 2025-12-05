class Calculator:
    num = 100  # class variables

    # default Constructor

    def __init__(self, a, b):
        self.firstNumber = a  # instance Variables
        self.secondNumber = b
        print("Constructor called")

    def getData(self):
        print("i am now executing as a method in a class")

    def Summation(self):
        return self.firstNumber + self.secondNumber +self.num


obj = Calculator(2, 3)
obj.getData()
print(obj.Summation())
