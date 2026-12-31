## Number Guessing Game
hidden_number = 666
number = int(input("Guess a number between 1 and 1000: "))

while number != hidden_number:
    if number > 1000 or number < 1 :
        print("Wrong guess! Try again.")
    elif number != hidden_number :
        print("Wrong guess! Try again.")
    number = int(input("Guess a number between 1 and 1000: "))
print("Congratulations! You guessed the correct number.")