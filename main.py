# survive as a cs student (?) time game thing

# Final Project
# CS 111, Hayes & Reckinger
# Alyssa Mercado, Days in the life of a CS major

import turtle
import tkinter as TK
import random

#sets up turtle
s = turtle.getscreen()
t = turtle.Turtle()

#global variables
time = 0
day = 0
brains = 0
sleep = 0
happiness = 0
school_return = ''
score = 0 
cloud_icon = turtle.Turtle()
energy_drink = turtle.Turtle()


def main_screen(x,y):
    global time, day, brains, sleep, happiness
    s.clearscreen()
    time += 7
    day += 1
    if day == 4:
        s.clearscreen()
        end_screen()
    else:
        s.bgcolor('lavender')
        turtle.tracer(False)

        #time and date at the top
        time_text = turtle.Turtle()
        time_text.penup()
        time_text.hideturtle()
        time_text.goto(-325,300)
        time_text.color('mediumpurple') #below, changes depending on time variable
        time_text.write(str(time) + ':00am', False, align = "left", font = ('calibri',18,'normal'))
        date_text = turtle.Turtle()
        date_text.penup()
        date_text.hideturtle()
        date_text.goto(325,300)
        date_text.color('mediumpurple')#changes depending on day variable
        date_text.write('Day '+ str(day), False, align = 'right', font = ('calibri', 18, 'normal'))

        #choose where to go to text
        choose_text = turtle.Turtle()
        choose_text.penup()
        choose_text.hideturtle()
        choose_text.goto(0,200)
        choose_text.color('mediumpurple')
        choose_text.write('choose where to go!', False, align='center', font = ('Calibri', 30, 'bold'))

        #stats at the bottom of screen
        brains_text = turtle.Turtle()
        brains_text.penup()
        brains_text.hideturtle()
        brains_text.goto(-180,-280) #stats for 'smarts' or study time
        brains_text.color('mediumpurple')
        brains_text.write('brains = '+ str(brains), False, align='center', font = ('Calibri', 18, 'normal'))
        brains_text.goto(0,-280)
        brains_text.write('happiness = '+ str(happiness), False, align = 'center', font = ('calibri', 18, 'normal'))
        sleep_text = turtle.Turtle()
        sleep_text.penup()
        sleep_text.hideturtle()
        sleep_text.goto(180,-280)
        sleep_text.color('mediumpurple') #stats for sleep time
        sleep_text.write('sleep = '+ str(sleep), False, align='center', font = ('Calibri', 18, 'normal'))

        #school button 
        school_icon = turtle.Turtle()
        turtle.addshape('school_icon.gif')
        school_icon.shape('school_icon.gif')
        school_icon.penup()
        school_icon.goto(-200,-30)
        
        #home button 
        house_icon = turtle.Turtle()
        turtle.addshape('house_icon.gif')
        house_icon.shape('house_icon.gif')
        house_icon.penup()
        house_icon.goto(200,-30)

        turtle.tracer(True)
        if day == 1:
            school_icon.onclick(school_game)
        else:
            school_icon.onclick(school)
        house_icon.onclick(home)
    

def check():
    global cloud_icon, energy_drink, score
    #will check if energy drink got the cloud and make another
    if energy_drink.distance(cloud_icon.xcor(), cloud_icon.ycor()) < 30:
        score += 1
        cloud_icon.hideturtle()
        cloud_icon.goto(random.randint(-300,300), (random.randint(-300,300)))
        cloud_icon.showturtle() 
        
def up():
    global energy_drink
    energy_drink.setheading(90)
    energy_drink.forward(15)
    check()

def down():
    global energy_drink
    energy_drink.setheading(270)
    energy_drink.forward(15)
    check()

def left():
    global energy_drink
    energy_drink.setheading(180)
    energy_drink.forward(15)
    check()

def right():
    global energy_drink
    energy_drink.setheading(0)
    energy_drink.forward(15)
    check()

def school_game(x,y):
    global time, day, brains, sleep, happiness, school_return, cloud_icon, energy_drink

    s.clearscreen()
    s.bgcolor('azure')
    time+= 7
    #game explanation 
    game_text = turtle.Turtle()
    game_text.penup()
    game_text.hideturtle()
    game_text.color('salmon')
    game_text.goto(0,300)
    game_text.write('collect as many clouds as you can', False, align = 'center', font = ('calibri', 15, 'bold'))
    game_text.goto(0,275)
    game_text.write('in 20 seconds so you dont get bored!', False, align = 'center', font = ('calibri', 15, 'bold'))
    game_text.goto(0,-250)
    game_text.write('each cloud collected is points to \'extra credit\'', False, align = 'center', font = ('calibri', 15, 'italic'))
    #sets up energy icon
    turtle.addshape('energy_drink.gif')
    energy_drink.shape('energy_drink.gif')
    energy_drink.penup()
    energy_drink.goto(0,0)
    energy_drink.speed(0)

    #cloud game
    s.listen() #energy drink movements
    s.onkey(up, 'Up')
    s.onkey(down, 'Down')
    s.onkey(left, 'Left')
    s.onkey(right, 'Right')
    #sets up cloud icon and moves the cloud
    turtle.addshape('cloud_icon.gif')
    cloud_icon.shape('cloud_icon.gif')
    cloud_icon.penup()
    cloud_icon.goto(random.randint(-300,300), (random.randint(-300,300)))

    #timer that sends you to home screen
    school_return = True
    s.ontimer(gohome, 20000)

def school(x,y):
    global time, day, brains, sleep, happiness, school_return
    s.clearscreen()
    s.bgpic('school_room.gif')
    school_return = True
    time += 1
    #school screen and time in corner 
    school_time = turtle.Turtle()
    school_time.penup()
    school_time.hideturtle()
    school_time.goto(-325,300)
    school_time.color('navy') #below, changes depending on time variable
    if time <= 12:
        actual_time = time
    else:
        actual_time = time%12
    time_word = ''

    if time <= 11:
        time_word = 'am'
    else:
        time_word = 'pm'
    school_time.write(str(actual_time) + ':00' + time_word, False, align = "left", font = ('calibri',18,'normal'))
    school_time.goto(0, 190)
    school_time.write('You\'re working hard at school!', False, align = 'center', font = ('calibri', 20, 'bold'))
    school_time.goto(0,120)
    school_time.write('you\'ll get to go home in a few seconds', False, align = 'center', font = ('calibri', 18, 'italic'))
    time +=6
    s.ontimer(gohome, 7000)


def gohome():
    global school_return, energy_drink, cloud_icon
    s.clearscreen()
    s.bgcolor('bisque')
    #text set up
    return_text = turtle.Turtle()
    return_text.penup()
    return_text.hideturtle()
    return_text.color('mediumpurple') 
    #trying to let the school minigame run again 
    cloud_icon.hideturtle()
    energy_drink.hideturtle()
    #explanation that changes depending on how the user got here
    if school_return == True:
        return_text.goto(0,200)
        return_text.write('You\'ve completed school for today!', False, align = 'center', font = ('calibri', 20, 'normal'))
    elif time >= 24:
        return_text.goto(0,200)
        return_text.write('You\'ve completed a day!', False, align = 'center', font = ('calibri', 24, 'normal'))
    else:
        return_text.goto(0,200)
        return_text.write('You\'ve done something productive!', False, align = 'center', font = ('calibri', 24, 'normal'))

    #what to do  for next screen
    return_text.goto(0,-210) 
    return_text.write('Click the house', False, align= 'center', font = ('Calibri', 28, 'normal'))
    return_text.goto(10,-300)
    return_text.write('to return to home or\ngo to the next screen!', False, align= 'center', font = ('Calibri', 28, 'normal'))
    #house icon to click below
    house_icon = turtle.Turtle()
    turtle.addshape('house_icon.gif')
    house_icon.shape('house_icon.gif')
    house_icon.penup()
    house_icon.goto(0,-20)
    house_icon.onclick(home)

def home(x,y):
    global time, day, brains, sleep, happiness, school_return
    s.clearscreen()
    s.bgpic('home_screen.gif')
    school_return = False
    #the homescreen will flash if I don't run the turtle.tracer(False) before the code starts
    if time >= 24:
        turtle.tracer(False)
    

    #bottom text for next options
    options_text = turtle.Turtle()
    options_text.penup()
    options_text.hideturtle()
    options_text.goto(-10,180)
    options_text.color('indigo')
    options_text.write('click \'r\' to rest\n\nclick \'s\' to study\n\nclick \'o\' to go out', False, 
    align = 'center', font = ('calibri', 16, 'bold'))

    #onkey options
    s.listen()
    s.onkey(rest,'r')
    s.onkey(study,'s')
    s.onkey(go_out, 'o')

    if time >= 24:
        time = 0 
        main_screen(0,0)
        turtle.tracer(True)

def rest():
    global time, day, brains, sleep, happiness
    s.clearscreen()  
    s.bgpic('bedroom.gif')
    
    #time in corner 
    time_text2 = turtle.Turtle()
    time_text2.penup()
    time_text2.hideturtle()
    time_text2.goto(-325,300)
    time_text2.color('mediumpurple') #below, changes depending on time variable
    if time <= 12:
        actual_time = time
    else:
        actual_time = time%12
    time_word = ''

    if time <= 11:
        time_word = 'am'
    else:
        time_word = 'pm'
    time_text2.write(str(actual_time) + ':00' + time_word, False, align = "left", font = ('calibri',18,'normal'))
    # quick disclaimer 
    time_text2.goto(0,300)
    time_text2.write('you\'ll wake at 6am after this', False, align = 'center', font = ('calibri', 16, 'italic'))
    #asks how many hours they want to rest/sleep
    sleep_question = True
    while sleep_question == True:
        sleep_time = s.textinput('Bedroom', 'How many hours do you want to sleep for?')
        if sleep_time.isdigit():
            sleep += int(sleep_time)
            time += int(sleep_time)
            s.ontimer(gohome, 1000)
            sleep_question = False
        else:
            sleep_question = True

def study():
    global time, day, brains, sleep, happiness
    s.clearscreen()
    s.bgpic('study_comp.gif')

    #time in corner 
    time_text3 = turtle.Turtle()
    time_text3.penup()
    time_text3.hideturtle()
    time_text3.goto(-325,300)
    time_text3.color('mediumpurple') #below, changes depending on time variable
    if time <= 12:
        actual_time = time
    else:
        actual_time = time%12
    time_word = ''

    if time <= 11:
        time_word = 'am'
    else:
        time_word = 'pm'
    time_text3.write(str(actual_time) + ':00' + time_word, False, align = "left", font = ('calibri',18,'normal'))

    #asks how many hours they want to study for exam
    study_question = True
    while study_question == True:
        study_time = s.textinput('Computer', 'How many hours do you want to study for?')
        if study_time.isdigit():
            brains += int(study_time)
            time += int(study_time)
            s.ontimer(gohome, 1000)
            study_question = False
        else:
            print('error')
            study_question = True
    
def throw_money(x,y):
    #sets up money and actions
    money2 = turtle.Turtle()
    money2.hideturtle()
    turtle.addshape('money.gif')
    money2.shape('money.gif')
    money2.penup()
    money2.goto(x,y)
    money2.showturtle()
    money2.left(90)
    money2.forward(200)

def go_out():
    global time, day, brains, sleep, happiness
    s.clearscreen()
    s.bgpic('night_out.gif')

    #time in corner 
    time_text4 = turtle.Turtle()
    time_text4.penup()
    time_text4.hideturtle()
    time_text4.goto(-325,300)
    time_text4.color('snow') #below, changes depending on time variable
    if time <= 12:
        actual_time = time
    else:
        actual_time = time%12
    time_word = ''

    if time <= 11:
        time_word = 'am'
    else:
        time_word = 'pm'
    time_text4.write(str(actual_time) + ':00' + time_word, False, align = "left", font = ('calibri',18,'normal'))

    #asks how many hours they want to go out for
    out_question = True
    while out_question == True:
        out_time = s.textinput('City', 'How many hours do you want to go out for?')
        if out_time is None:
            out_question = False
        elif out_time.isdigit():
            happiness += int(out_time)
            time += int(out_time)
            out_question = False
        else:
            print('error')
            out_question = False

    #game explanation
    game_text = turtle.Turtle()
    game_text.penup()
    game_text.hideturtle()
    game_text.goto(0,-250)
    game_text.color('snow') 
    game_text.write('You have 5 seconds to \nclick above to spend money!', False, align = 'center', font = ('calibri', 20, 'normal' ))

    #game for 10 seconds
    money = turtle.Turtle()
    turtle.addshape('money.gif')
    money.shape('money.gif')
    money.penup()
    money.goto(0,-100)
    money.onclick(throw_money)
    s.ontimer(gohome, 5000)

def end_screen():
    global time, day, brains, sleep, happiness, score
    s.clearscreen()
    s.bgcolor('rebeccapurple')

    #tells you what it is
    end_text = turtle.Turtle()
    end_text.penup()
    end_text.hideturtle()
    end_text.goto(0,150)
    end_text.color('seashell')
    end_text.write('Congrats, you\'ve completed the whole game!', False, align = 'center', font = ('calibri', 20, 'bold'))
    end_text.goto(0,-25)
    #decides your exam score
    if sleep >= 10 and brains >= 9 and happiness >= 8:
        end_text.write('You feel happy, well rested, and\n got a perfect score on your exam!', False, align = 'center', font = ('calibri', 20, 'normal'))
    elif brains >= 8 and score > 5:
        end_text.write('You did amazing on your exam\n from working hard in school!', False, align = 'center', font = ('calibri', 20, 'normal'))
    elif sleep <10 and brains >= 8 and happiness >= 5:
        end_text.write('You\'re tired, but you\n did good on your exam!', False, align = 'center', font = ('calibri', 20, 'normal'))
    elif sleep <10 and happiness <8:
        end_text.write('You did okay, but you\'re\n not feeling too good', False, align = 'center', font = ('calibri', 20, 'normal'))
    else:
        end_text.write('You didn\'t do too well! Try again', False, align = 'center', font = ('calibri', 20, 'normal'))


#start screen 
s.bgcolor('thistle')
#sets up starting text 
start_text = turtle.Turtle()
start_text.penup()
start_text.hideturtle()
start_text.goto(0,180)
start_text.color('indigo')
start_text.write('Welcome to the life of CS student!', False, align='center', font=('Calibri', 25, 'italic'))
start_text.goto(0,90)
start_text.write('Your exam is in 3 days, can you prep in time?', False, align='center', font=('Calibri',20,'italic'))
start_text.goto(0,15)
start_text.write('Click below to start!', False, align = 'center', font = ('calibri', 20, 'bold'))

#start button 
start_button = turtle.Turtle()
turtle.addshape('start_button.gif')
start_button.shape('start_button.gif')
start_button.penup()
start_button.goto(0,-120)
i = 0
while i != 6:
    start_button.speed(1)
    start_button.forward(40)
    start_button.backward(40)
    i +=1

#for the main function
start_button.onclick(main_screen)

#sets up canvas size
canvas_size = 700
s.setup(width = canvas_size + 10, height = canvas_size + 10)
s.screensize(canvas_size, canvas_size)


turtle.mainloop()