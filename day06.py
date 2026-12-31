## Number Guessing Game
hidden_number = 666
number = int(input("Guess a number between 1 and 1000: "))

while number != hidden_number:

    if number < 1 or number > 1000:
        print("Please enter a number within the range of 1 to 1000.")

    else:
        print("Wrong guess! Try again!")

    number = int(input("Guess a number between 1 and 1000: "))

print("You guessed the correct number! Congratulations!")