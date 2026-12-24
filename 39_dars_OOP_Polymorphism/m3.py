class Shape:
    def __init__(self, length=5, symbol="*"):
        self.setLength(length)
        self.setSymbol(symbol)
    def setSymbol(self, symbol):
        if symbol=="" or len(symbol)>1:
            symbol="*"
        self.symbol=symbol
    def setLength(self, length):
        if length<=0:
            length=5
        self.length=length

class Line(Shape):
    def show(self):
        return self.symbol*self.length

class Triangle(Shape):
    def show(self):
        natija=""
        for i in range(1, self.length+1):
            natija+=self.symbol*i+"\n"
        return natija

class Rectangle(Shape):
    def show(self):
        natija=""
        for i in range(1, self.length+1):
            natija+=self.length*self.symbol+"\n"
        return natija

class NullShape(Shape):
    def show(self):
        return ""


shapes= [
	Line(5),
	Triangle(4),
	Rectangle(3),
	NullShape()
]

for shape in shapes:
	print(shape.show())
	print()