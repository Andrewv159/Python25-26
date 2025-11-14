import turtle
bob = turtle.Turtle()

def home():
  bob.penup()
  bob.home()
  bob.pendown()
  
def optical_illusion(c, lines, angle, step):
    bob.color(c)
   
    for times in range(lines):
       bob.forward(times * step)
       bob.right(angle)


