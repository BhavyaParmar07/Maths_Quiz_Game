# Importing the modules
import random as rad
import time

# Defining the veriables
MIN_NUMBER = 3
MAX_NUMBER = 12
TOTAL_PROBLEMS = 10

# Intro - Maths Quiz Game.
def display_intro():
    print("\n==================== Maths Quiz Game. ====================\n")

# Making an Equation Randomly.
def display_questions():
    operater_list = ["+", "-", "*"]
    num_1 = rad.randint(MIN_NUMBER, MAX_NUMBER)
    num_2 = rad.randint(MIN_NUMBER, MAX_NUMBER)
    main_operater = rad.choice(operater_list)

    expr = str(num_1) + " " + main_operater + " " + str(num_2)
    answer = eval(expr)
    return expr, answer

# --Starting the game--
def ans_input():
    wrong = 0
    input("Press Enter To start! ")
    print("-----------------------------")
    start_time = time.time()

# Creating the loops to generate the equations again & again
    for i in range(TOTAL_PROBLEMS):
        expr, answer = display_questions()
        while True:
            user_ans = input("Problem #" + str((i + 1)) + " " + expr + " = ")
            if user_ans == str(answer):
                break
            wrong += 1

    end_time = time.time()
    total_time = round(end_time - start_time, 2)
    print("-----------------------------")
    print("Nice Work!")
# Wrong_count
    print(f"You got {wrong} wrong")
    print("-----------------------------")
# Total_time taken
    print(f"Time = {total_time} second")
    print("-----------------------------\n")
# --Ending the game--

# main() function to call all the functions at one's
def main():
    display_intro()
    display_questions()
    ans_input()

main()