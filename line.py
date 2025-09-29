from point import point

class line:
    def __init__(self,start:point,end:point):
        self.start=start
        self.end=end

        def __str__(self):
            return f"line({self.star}to{self.end})"