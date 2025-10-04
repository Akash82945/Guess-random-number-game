import random

def game():
    
    print("🎮Welcome the Number guessing Game.🎮")
    
    number =random.randint(1,50)
    attempts = 7
    score = 0
    
    for i in range(1,attempts+1):
        guess = int(input(f"Guess the number{i}- Between(1,50):- "))
        
        if guess == number:
            print("You win.🎉")
            score = (attempts - i + 1) * 10 
            break
            
        elif guess < number:
            print("It's too low.⬇")
        
        else:
            print("It's too high.⬆")
            
    if score == 0:
        print(f"❌Out of attempts. The correct Number is {number}")
        
        
while True:
    game()
    choise = input(f"Do yo want to play again-(Y/N):- ").lower
    if choise!='Y':
        print("Thanks for playing. Good bye.👋")
    break