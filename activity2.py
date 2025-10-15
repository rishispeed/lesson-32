import random
options=["rock","paper","scissors"]

while True:
    user =input( "choose from rock,paper,scissors  ").lower()
    comp=random.choice(options)
    print(f"computer chose this option {comp} ")
    if user ==comp:
        print("Its a tie")
    elif(user == "rock" and comp=="Scissors") or (user == "paper" and comp=="rock") or (user == "scissors" and comp=="paper"):
        print("You Win!!")
    else:
        print("you win")