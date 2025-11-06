import turtle
turtle.Screen().bgcolor ("light blue")
turtle.Screen().setup (300, 400)
# Create a turtle object
pen = turtle.Turtle()
pen.shape ("turtle")
pen.color ("green")

# Set the speed of the turtle (optional, 0 is fastest)
pen.speed(1) 

# Define the side length of the square
side_length = 100

# Draw the square using a loop
for _ in range(4):
    pen.forward(side_length)  # Move the turtle forward by the side length
    pen.left(90)              # Turn the turtle left by 90 degrees

# Keep the window open until closed manually
turtle.done()