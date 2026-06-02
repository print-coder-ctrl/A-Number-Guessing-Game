print('This is a basic number guessing game!!')
print('--------------------------------------')

import random

number = random.randint(1,10)
tries = 0

while True:
    guess = int(input('Guess a number between 1 and 10: '))
    tries += 1

    if guess == number:
        print("🎉 Correct! You guessed it in", tries, "tries!")
        break
    
    elif guess < number:
        print("📉 Too low!")

    elif guess > number:
         print("📈 Too high!")