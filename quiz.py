import turtle 
import sys
turtle_1 = turtle.Turtle()
turtle_1.shape ("turtle")
turtle_1.color("lime")
turtle_1.shapesize(5)
print ("is it safe to share private information to strangers no or yes")
a = input()
if (a == "yes"):
    print("incorrect turtle is mad")
    while(True):
        turtle_1.color("red")
        last = input()
        if (last == "q"):
            sys.exit
            print("this doesnt work LOL press control c to force shut down of terminal")
if (a == "no"):
    print("correct, next question if someone messaged you a wierd message should you tell parents? no, yes?")
    b = input()
if (b == "yes"):
    print("correct turtle is even happier now")
    while(True):
        turtle_1.color("yellow")
        last = input()
        if (last == "q"):
            sys.exit
            print("this doesnt work LOL press control c to force shut down of terminal")
if (b == "no"):
    print("incorrect turtle is mad")
    while(True):
        turtle_1.color("red")
        last = input()
        if (last == "q"):
            sys.exit
            print("this doesnt work LOL press control c to force shut down of terminal")
# finished this is the entire thing this was super easy.