import random 
number = random.randint(1,100)
guess_count = 0
while True:
    guess = input("Guess a number between 1 and 100. ")
    guess_count += 1
    try:
        guess = int(guess)
        if guess > 100 or guess < 1:
            print("Please only enter numbers between 1 and 100.") 
        elif guess < number:
            print("Too low")
        elif guess > number:
            print("Too high")
        else:
            print("Correct!")
            break
    except ValueError:
        print("Try again. ")
print(f"Well done! You took {guess_count} guesses. ")