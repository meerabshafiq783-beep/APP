import tkinter as tk #tkinter is Python GUI library 
from line import line     #using line class 

class Canvas:
 def __init__(self,width=400, Height=400):
  self._root=tk.TK()       #making a canvas
  self._root.title("DRAWING CANVAS")
  #making tkinter canvas inside the window
  self._tk_canvas=tk.canvas(self._root,width=width,Height=Height,bg="white")
  self._tk_canvas.pack()
  self._lines=[]    #list to keep all line objects

  def add_line(self, start,end):
   line=Line(start,end)      #make a line object
   self._line.append(line)   #store in list
    #draw on tkinter window
   self._tk_canvas.create_line(start.x,start.y,end.x,end.y,fill="black")
   
   def show(self):      #show the window nad tkinterloop keeps window open
    self._root.mainloop()
