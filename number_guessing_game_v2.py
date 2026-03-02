import random
# step 1: we will start a loop 
while True:
    secret_number = random.randint(1,100)
    attempts = 3
    # step 2: we added the welcome and attempt function in it so the it we can see the gaps
    print("Welcome to the Advance number guessing game")
    print("You have 3 attempts only","Best of luck")

    # step 3: we added the for loop functions to provide the know the attempts
    for i in range(1,attempts + 1):
        guess = int(input("Enter your guess: "))
        if guess > secret_number:
            print("your guess is to high")
        elif guess < secret_number:
            print("your guess to low")
        else:
            print("congrats you did it")
            break
       
        print("Attempt left", attempts - i)

# step 4: we added the break function to end 1 and restart other
    else:
        print("sorry buddy you lost","because computer choose ->>",secret_number)
        print("Better luck next time")

  # step 5 : Asking to restart the game again
    play_again = input("You want to play again? (yes/no):").lower()
    if play_again != "yes":
        break




        
