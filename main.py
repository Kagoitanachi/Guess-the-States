import turtle

import pandas

screen = turtle.Screen()
screen.title("U.S.A States Game")
image = "blank_states_img.gif"
screen.setup(width=740, height=520)
screen.addshape(image)
turtle.shape(image)


# def get_mouse_click_coordinates(x, y):
# """This function will print the location of x and y coordinates after we click on the map image"""
#     print(x, y)  # this will show in the console when we click on the map what are the x and y on the map (need it for all maps)


data = pandas.read_csv("50_states.csv")
all_states = data.state.to_list()  # we take the state column and turn it to list, so we can check the answer
guess_the_states = []  # we create and empty list which will see in the game if we get all states until it ends the game

while len(guess_the_states) < 50:  # we know there is 50 states so if the list of guess the states is not 50 it will repeat asking

    # *** create window for the answer and add to the len of the states the number of guessing states and .title() will change the 1st letter capital ***
    answer_state = screen.textinput(title=f"{len(guess_the_states)}/50 States", prompt="Guess a State name.").title()
    # print(answer_state)

    if answer_state == "Quit":  # careful the answer is .title() so it will be with capital 1st letter so "Quit" must be capital
        missing_states = [state for state in all_states if state not in guess_the_states]  # this code will take all lines bellow
        # missing_states = []  # we create a list that will hold the states we are missing
        # for state in all_states:
        #     if state not in guess_the_states:
        #  missing_states.append(state)
        #  print(missing_states)
        missing = pandas.DataFrame(missing_states)  # we create a new data that hold the missing states in pandas
        missing.to_csv("missing_states.csv")  # we create csv file that hold the missing states.
        break  # this is mean if we write quit it will exit the game.

    if answer_state in all_states:  # if we didn't convert the all states to list we can't check it in this code!
        guess_the_states.append(answer_state)  # we append every answer to the empty list, so it will go up to 50 and win
        t = turtle.Turtle()  # creating a turtle object
        t.hideturtle()
        t.penup()
        state_data = data[data.state == answer_state]  # we create a value that see if the data state is == to user answer
        t.goto(state_data.x.item(), state_data.y.item())  # that .item() means that we hold only 1 item at the time
        t.write(answer_state)
    # turtle.write(state_data.state.item())  # if we really want to hold the state from the data not from user answer
    # we can use this item() method to hold only the item

# turtle.onscreenclick(get_mouse_click_coordinates)
# turtle.mainloop()   # this keep our screen open when we click on it.