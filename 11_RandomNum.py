import random

highest = 10
try_count = 1
answer = random.randint(1, 10)

print("Guess a number between 1 to {}.\nYou've got maximum of 10 attempts.".format(highest))
guess = int(input())

if guess == answer:
    print("Well done, you guessed it in first try")
else:
    while guess != answer:
        try_count += 1
        if try_count < 11:
            if answer < guess:
                print("guess lower or enter 0 to exit [guess count#: {}]".format(try_count))
            else:
                print("guess higher or enter 0 to exit [guess count#: {}]".format(try_count))
            guess = int(input())
            if guess == 0:
                print("Exiting the game...")
                break
            if guess == answer:
                if try_count % 10 == 1 and try_count not in range(11, 21):
                    print("You've got it in {}st try".format(try_count))
                elif try_count % 10 == 2 and try_count not in range(11, 21):
                    print("You've got it in {}nd try".format(try_count))
                elif try_count % 10 == 3 and try_count not in range(11, 21):
                    print("You've got it in {}rd try".format(try_count))
                else:
                    print("You've got it in {}th try".format(try_count))
        else:
            print("Sorry, you've exceeded the maximum number of attempts.\nBetter luck next time.")
            break

