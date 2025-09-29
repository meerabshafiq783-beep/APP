from pentool import pentool

class turtlebot:
    
    def __init__(self, Canvas):
        self.pen = Pen(Canvas)

    def forward(self, distance):
        self.pen.forward(distance)

    def left(self, angle):
        self.pen.turn_left(angle)

    def right(self, angle):
        self.pen.turn_right(angle)

    def move_to(self, x, y):
        self.pen.move_to(x, y)
