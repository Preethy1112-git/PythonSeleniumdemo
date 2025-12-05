from OopsDemo import Calculator


class ChildImpl(Calculator): #inheritance
    num2 = 100

    def __init__(self):
        Calculator.__init__(self, 2, 10)
    def getcompleteData(self):
        return self.num2 + self.num + self.Summation()

obj = ChildImpl()
print(obj.getcompleteData())