from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("circle")
        self.penup()
        self.x_move=10
        self.y_move=10 # yaha or mai value change kar dun to jaise 1 to ball 
                       #sirf 1 pixle hi move hoga jis se help milega aur nahi to time method use kar sakte hai 
        self.move_speed = 0.1


    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move# yaha pr agar parenthese add kar 
                                         #di maine to int value determine nahi kar paayega 
        self.goto(new_x , new_y)

    def bounce_y (self):
        # for reverse or bounch back to 2nd partner 
        self.y_move*= -1

    def bounce_x (self):
        # for reverse or bounch back to 2nd partner 
        self.x_move*= -1
        self.move_speed *= 0.9 #this for increase te speed of the ball after bounced
    
    def reset_position(self):
        self.goto(0, 0)
        self.move_speed = 0.1 # after lose back to normal speed
        self.bounce_x()

