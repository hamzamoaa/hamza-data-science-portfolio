import random  # importing time and random
import time

total_score = 0  # this variable is for score
turns = 0  # this variable is for counting turns


def print_pause(the_text):
    print(the_text)
    time.sleep(2)


# this function prints the text with pausing for 2 seconds



def The_Choices(dis_1, dis_2, func_1, func_2):
    while True:
        choose = input("Choose 1 or 2: ")
        if choose == "1":
            time.sleep(2)
            print(dis_1)
            func_1()
            break
        elif choose == "2":
            time.sleep(2)
            print(dis_2)
            func_2()
            break
        else:
            print("Invalid choice, please choose 1 or 2.")


# this function for the choises
# and if the input are 1 or 2 it shows Invalid choice, please choose 1 or 2


def check_score():
    global total_score
    if total_score <= 0:
        print_pause("Your score reached 3, you lost the game ):")
        restart_game()

# this function if the score is 0 then game over


def scenarios():  # this is the starting message of the game
    global turns
    turns += 1
    print_pause("Your parents woke up suddenly and they were so scared!")
    print_pause("You ask them what's wrong.")
    print_pause("They say there is somebody at the house")
    print_pause("You look at your father... he no longer has hands!")
    print_pause("They need you to go to your brother's room")
    print_pause("Enter 1 to go to your brother's room without a weapon,")
    print("Enter 2 to go downstairs and get a weapon first.")
    The_Choices(
        "You go to your brother's room without a weapon.",
        "You go get a weapon first.",
        second_senario_1_1,
        second_senario_1_2,
    )


def second_senario_1_1():  # this is the first senario of the game
    global total_score  # this is scoring
    global turns
    turns += 1
    print_pause("You see in brother's room a man threatening your brother")
    print_pause("He is threatening your brother with a gun!")
    total_score += 1  # this is scoring
    print_pause(f"Your score is: {total_score}")
    print_pause("Enter 1 to run downstairs,")
    print("Enter 2 to fight without the weapon")  # there are 2 choises
    The_Choices(
        "You run downstairs.",
        "You fight without a weapon.",
        second_senario_1_1_1,
        second_senario_1_1_2,
    )


# second scenario


def second_senario_1_1_2():
    global total_score
    global turns
    turns -= 1
    print_pause("You died and lost the game ):")
    total_score -= 3
    print_pause(f"Your score is: {total_score}")
    return restart_game()  # this restarts the game because the player lost.


# another scenario


def second_senario_1_1_1():
    global total_score
    global turns
    turns += 1
    weapons = ["knife", "big_stick", "pen"]
    picked_weapon = random.choice(weapons)  # this is for random
    print_pause(f"You went downstairs and took a {picked_weapon}.")
    print_pause("You went back upstairs and go to your brother")
    print_pause("You see in brother's room a man threatening your brother")
    print_pause("You killed him with your weapon")
    total_score += 2
    print_pause(f"Your score is: {total_score}")
    check_score()
    third_senario_1()


# another scenario


def second_senario_1_2():
    global total_score
    global turns
    turns += 2
    weapons = ["knife", "big_stick", "pen"]
    picked_weapon = random.choice(weapons)
    print_pause(f"You went downstairs and took a {picked_weapon}.")
    print_pause("You went back upstairs and go to your brother")
    print_pause("You see in brother's room a man threatening your brother")
    print_pause("You killed him with your weapon")
    total_score += 3
    print_pause(f"Your score is: {total_score}")
    check_score()
    third_senario_1()


# another scenario
def third_senario_1():
    global total_score
    global turns
    turns += 1
    print_pause("But the man had his friends out")
    print_pause("They get in the house")
    print_pause("You go with your brother to your parents")
    print_pause("Enter 1 to break the window, Enter 2 to fight them")
    The_Choices(
        "You broke the window.", "You fight them.",
         third_senario_1_1, third_senario_1_2
    )


# another scenario


def third_senario_1_1():
    global total_score
    global turns
    turns += 1
    print_pause("Your whole family will escape but a man catches you")
    print_pause("You hide under the bed")
    total_score += 2
    print_pause(f"Your score is: {total_score}")
    check_score()
    print_pause("Enter 1 to wait, Enter 2 to fight them quietly")
    The_Choices(
        "You waited until they were gone and escaped safely.",
        "You fight them quietly.",
        third_senario_1_1_1,
        third_senario_1_2,
    )


# another scenario


def third_senario_1_2():
    global total_score
    global turns
    turns += 1
    print_pause("You wanna fight them")
    print_pause("You died and lost the game ):")
    total_score -= 5
    print_pause(f"Your score is: {total_score}")
    return restart_game()


# another scenario


def third_senario_1_1_1():
    global total_score
    global turns
    turns += 1
    print_pause("Congrats!! You won the game")
    total_score += 5
    print_pause(f"Your score is: {total_score}")


# another scenario


def restart_game():
    global total_score
    global turns
    while True:

        play_again = input("Do u want to play again?yes/no:").strip().lower()
        if play_again in ["yes", "no"]:
            break
        else:
            print("Invalid choice, please type 'yes' or 'no'.")
    if play_again == "yes":
        total_score = 0
        turns = 0
        game()
    else:
        print("Thank you for playing! Goodbye!")
        exit()
    
    
    

# this function restarts the game

def game():
    global total_score, turns
    while True:
        player_name = input("Enter your name: ").strip()
        if player_name:
            break
        else:
            print("Name cannot be empty.")
    scenarios()
    print(f"Your score is: {total_score}")
    print(f"Number of turns: {turns}")
    if total_score >= 5:
        print("Wow, good!")


if __name__ == "__main__":
    while True:  # this is the main while loop that starts the game
        game()  # this starts the game
        print(f"Your score is: {total_score} ,and turns:{turns}") 
        # to show the score at the end
        if total_score >= 5:
            print("Wow, good!")
        check_score()  # if the score=2 the game will restart
        restart_game()  # this restarts the game after playing
        break


