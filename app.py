import tkinter as tk
from point import point
from Turtlebot import turtlebot
from Canvas import Canvas

class App:
    
        def __init__(self):
         self.root = tk.Tk()
         self.root.title("Canvas Drawing Demo")
         self.canvas = tk.Canvas(self.root, width=400, height=400)
         self.canvas.pack()

        def run(self):
         print("Welcome to OOP Drawing Demo!\n")

        # POINT DEMO
        P = point(2, 3)
        Q = point(7, 4)
        R = P + Q  ``````````````````` 
        print("Point R = P + Q:", R)

        #  TURTLE DEMO (draw a square)
        bot = TurtleBot(self.canvas)
        bot.move_to(50, 200)   # start position

        for _ in range(4):     # draw square
            bot.forward(100)
            bot.left(90)

        # Zigzag 
        bot.move_to(200, 50)
        for i in range(5):
            bot.forward(50)
            bot.left(60 if i % 2 == 0 else -60)

        print("\nProgram completed successfully.")
        def render(self):
            self.root.mainloop()

if __name__ == "__main__":
    app = App()
    app.run()
