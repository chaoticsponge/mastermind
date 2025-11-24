
import random
# bar variable used as decoration
bar = ('=======================================================')
# numbers user can input
numbers = [1, 2, 3, 4, 5]
# colors that will be randomized
colors = ['blue', 'yellow', 'red', 'pink', 'white']
# color_num is colors associated with the users input (users will input number)
color_num = (' 1.Blue  2.Yellow  3.Red  4.Pink  5.White')
random_colors = ()
tries = 0


# randomize colors
def randomizer():
    global random_colors
    random_colors = (random.choices(colors, k=4))


# initial screen the user will see
def menu():
    global tries
    print(f'\n{bar}')
    print('        Welcome to the color game Mastermind!       ')
    print(bar)
    print('Are you ready to play?')
    print('1.Play')
    print('2.Instructions')
    print('3.Quit')
    ready = str(input('1, 2, 3: '))
    # user inputs 1 or 3 to begin/end the game 2 for instructions
    if ready == '1':
        randomizer()
        tries = 0
        ginput()
    elif ready == '2':
        print(bar)
        print('The computer will randomize colors.')
        print('You have to guess the colors in order.')
        print('There is no limit on your attempts, try to keep it low!')
        print('You can input numbers 1-5 for the respective colors.')
        print('You will get hints on if you are correct or not.')
        print('Goodluck!')
        print(bar)
        menu()
    elif ready == '3':
        print('goodbye :(')
        exit()
    else:
        print('invalid input')
        menu()


# Function to get user inputs
def ginput():
    # user inputs will be saved to the list and used in logic later
    userinput = []
    print(bar)
    print(f'\nYour color options are: \n{color_num}\n')
    print('Enter the number of the color you want!')
    print(f'This is your try #{tries + 1}')
    # uncomment the line below to see the answer for testing purposes
    # print(f'The answer is: \n{random_colors}\n for presentation purposes')
    print(bar)
    # loop to get user inputs
    for i in range(0, 4):
        print('Enter "end" to quit. Enter your color choice (1-5) {}: '.format(i+1))
        userchoice = str.lower(input())
        # user can choose to exit the game by typing 'end'
        if userchoice == 'end':
            menu()
        else:
            # checks if user has entered an invalid input (anything besides 'end' or numbers 1-5)
            try:
                userchoice = int(userchoice)
            except ValueError:
                print('!!Invalid input!!')
                ginput()
        if userchoice not in numbers:
            print('!!Invalid input!!')
            ginput()
        else:
            # valid inputs (numbers) are added to the userinput variable list
            int(userchoice)
            userchoice = userchoice - 1
            userinput.append(userchoice)
    print('=======================================================')
    # game function does the logic of the game
    game(userinput)


# logic for the game
def game(userinput):
    # tries counts how many attempts the user takes
    # wrong = correct color in wrong position counter
    # correct = correct color in correct position counter
    global tries
    wrong = 0
    correct = 0
    tries = tries + 1
    # user picked colors list (converted user inputted number to the associated color)
    user_color_list = []
    # copy of random_colors to help count 'wrong' var
    local_randomlist = random_colors.copy()
    for u, r in zip(userinput, random_colors):
        # converts user number to letter and adds to the list
        usercolor = colors[u]
        user_color_list.append(usercolor)
        # check if user got all correct
        if user_color_list == random_colors:
            if tries == 1:
                print(
                    f'Congratulations! You got it all correct in {tries} guess!')
            else:
                print(
                    f'Congratulations! You got it all correct in {tries} guesses.')
            menu()
        # skips the loop if the input is not in the random list of choices
        elif usercolor not in random_colors:
            continue
        # keeps track of correct colors in correct positions and removes the color from local_randomlist
        elif usercolor == r:
            correct = correct + 1
            local_randomlist.remove(usercolor)
        continue
    # loop through remaining colors skipping correct color correct position
    for u, r in zip(userinput, random_colors):
        usercolor = colors[u]
        if usercolor == r:
            continue
        # if color is present and in wrong position (ignoring duplicate user inputs) then adds 1 to wrong counter
        if usercolor in local_randomlist:
            wrong = wrong + 1
            local_randomlist.remove(usercolor)
    # if statements is for grammar only. Tells the user how many correct colors in correct/wrong position
    if correct == 1:
        print(f'You have {correct}  correct color in the correct position')
    else:
        print(f'You have {correct} correct colors in the correct position')
    if wrong == 1:
        print(f'You have {wrong} correct color in the wrong position')
    else:
        print(f'You have {wrong} correct colors in the wrong position')
    # if user does not win, they try again
    ginput()


menu()
