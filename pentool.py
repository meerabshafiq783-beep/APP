from point import point  #using point from point class
from Canvas import Canvas #using canvas from canvas class

class pentool:
    def __init__(self, Canvas: Canvas): #connecting canvas with pen
        self._Canvas=Canvas 
        self._cp=Point(0,0)
        self._angle=0     #cp is current position of point

        def move_to(self, x, y):
            self._cp=Point(x,y)  #just changing position of pen not adding line in it
        
        def line_to(self,x ,y):
            new_point=Point(x,y)
            #now drawing line from cp to new point
            self._Canvas.add_line(self.cp,new_point)
            self._cp=new_point

            def turn_left(self,angle):
                self._angle+=angle      #turn left by angle degree

            def tun_right(self,angle):
                self.angle-=angle        #turn right by angle degree

            def get_position(self):
                return self.cp #returns the current position of pen