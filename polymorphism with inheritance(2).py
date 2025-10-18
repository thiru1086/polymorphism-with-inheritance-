class shape:
    def no_of_sides(self):
        print("This shape has many sides")
class Square(shape):
    def on_of_sides(self):
        print("A square has 4 sides")
# Create objects
s1 = shape()
s2 = Square()
# Callling the method
s1.no_of_sides()
s2.on_of_sides()
