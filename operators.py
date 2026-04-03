class Box:
    def __init__(self, size):
        self.size = size
    def __It__(self, other):
        if self.size < other.size:
            return "Box1 is smaller"
        else:
            return "Box2 is smaller"
    def __eq__(self, other):
        if self.size == other.size:
            return "Both boxes are same size"
        else:
            return "Sizes are different"
box1 = Box(10)
box2 = Box(20)
print("Sizes:", box1.size, box2.size)
print(box1 < box2)
box3 = Box(15)
box4 = Box(15)
print("Sizes:", box3.size, box4.size)
print(box3 == box4)