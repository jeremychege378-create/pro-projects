import random

choices = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0


while True:
    computer = random.choice(choices)

    user = input("Chagua rock, paper, au scissors:").lower()
    if user =="quit":
        print("Bye!")
        break

    print("Wewe:", user)
    print("Computer:", computer)

    if user == computer:
        print("Draw!")

    elif user =="rock" and computer =="scissors":

        print("Umeshinda!")
        user_score +=1
    elif user =="paper" and computer =="rock":
        print("Umeshinda")
        user_score +=1
    elif user =="scissors" and computer =="paper":
        print("umeshinda")
        user_score +=1
    else:
        print("Computer imeshinda")
        computer_score +=1

    print("Score - Wewe:",user_score, "Computer:", computer_score)
