import random 
secretnumber = random.randint(1,100)
guess=0


try: 
    while True:
        number=int(input("Choose the number between 1 to 100 :-"))
        guess+=1
        if number < 1 or number >100:
            print("invalid input")
        elif number<secretnumber:
            print(f"{number} is less than the actual number")
            
        elif number>secretnumber:
            print(f"{number} is greater than the actual number")
          
        else:
            print(f" You won the game, You are a champion you guessed the number right in {guess} attempts")
            break
except Exception as err:
    print(f"error occurred as {err}")
