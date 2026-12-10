#Word guessing game

import random

elements = ["vegetables", "fruits", "things"]
vegetables = ["carrot", "broccoli", "spinach", "eggplant", "cauliflower", "pea", "beans"]
fruits = ["apple", "banana", "orange", "mango", "lychee", "starfruit", "dragonfruit"]
things = ["desk", "laptop", "eraser", "pencil", "bag", "toy", "bottle", "table"]
guess_letters = []

print("Welcome to the Word-Guess Game!\n")
print("You will be given exactly five lives to guess the word.\n")
lives = 5
print("Categories: Vegetables, Fruits, Things")


veg_choice = random.choice(vegetables)
thing_choice = random.choice(things)
fruit_choice = random.choice(fruits)

while True :
    user_input = input("Choose a category: ").lower()
    if user_input not in elements:
        print("Invalid Input!!")

    else:
        while lives >0:
            display = ""
            guess = input("Guess a letter: ").lower()
            guess_letters.append(guess)

            if user_input == "vegetables":
                if guess not in veg_choice:
                    lives -= 1
                    print(f"Lives now: {lives}")

                for letter in veg_choice:
                    if letter in guess_letters:
                        display += letter + " "
                    else:
                        display += "_ "

                print("Word: "+ display)
                print("\n")
                print("Guessed so far: " + ",".join(guess_letters))
                print("\n")

            elif user_input == "fruits":
                if guess not in fruit_choice:
                    lives -= 1
                    print(f"Lives now: {lives}")

                for letter in fruit_choice:
                    if letter in guess_letters:
                        display += letter + ""
                    else:
                        display += "_ "

                print("Word: " + display)
                print("\n")
                print("Guessed so far: "+ ",".join(guess_letters))
                print("\n")

            else:
                if guess not in thing_choice:
                    lives -= 1
                    print(f"Lives now: {lives}")

                for letter in thing_choice:
                    if letter in guess_letters:
                        display += letter + " "
                    else:
                        display += "_ "

                print("Word: " + display)
                print("\n")
                print("Guessed so far: "+ "," .join(guess_letters))
                print("\n")

            if "_" not in display:
                 print("You guessed it!!")
                 break

        if lives == 0:
             print("Game Over!!")



