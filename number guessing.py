import random
secret=random.randint(1,100)
print("Welcome to Number Guessing Game!!")
attempts=0
while attempts<5:
    guess=int(input("Enter Your Guessing Number:"))
    attempts+=1
    if guess<secret:
        print("Too Low")
    elif guess>secret:
        print("Too High")
    else:
        print("Congratutlations!","You have guessed the number in",attempts,"attempts")
        break

if attempts==5 and guess!=secret:
    print("Game Over")
    print("The correct number was",secret)
    
            
    
