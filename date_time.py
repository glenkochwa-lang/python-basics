import random
playing = True
number = random.randint(1,100)
attempts = 0
while playing:
    try:   
        guess = int(input("Choose a number between 1 - 100: "))
        attempts += 1
        
        if guess > number:
            print("Guess is high")
        elif guess < number:
                print("Guess is low")
        else: 
             print(f"You got it correct in {attempts} attempts") 
    except ValueError:
        print("Invalid")
