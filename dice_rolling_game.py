#loop
    # Ask: roll the dice
    # if user enters y
    #   generate two random numbers
    #   print number
    # if user enters n
    #   print thank you
    #   terminate
    # else
    #   print invalid input
import random

while True:
    choice = input('roll the dice? (y/n): ').lower()
    if choice == 'y':
        die1 = random.randint(1,6)
        die2 = random.randint(1,6)
        print(f'({die1}, {die2})')
    elif choice == 'n':
        print('thanks for playing!')
        break
    else:
        print('invaid choice')