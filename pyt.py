import turtle

def circle(direction="left"):
    N = 300

    for i in range(N):
        turtle.forward(1)
        
        if direction == "left":
            turtle.left(360/N)
        elif direction == "right":
            turtle.right(360/N)
        else:
            print("ERROR")
            return
        
def eight():
    circle("left")
    circle("right")

turtle.tracer(0)
turtle.shape("turtle")
turtle.speed(0)
for _ in range(6):
    eight()
    turtle.left(60)

turtle.update()
turtle.done()


