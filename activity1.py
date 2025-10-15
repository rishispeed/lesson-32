
import random 
nums=random.randint(1,100)

tries=0
print ("Guess the number between 1-100!!!")

while True:
    guess= int(input("Enter your guess "))
    tries=tries+1

    if guess<nums:
        print("It is too low")
    elif guess>nums:
        print("It is too high ")
    else:
        print(f"yeah!! great you guessed it correct in{tries} tries")