import random

def heads_or_tails():
    x = random.randint(0,1)
    if x == 0:
        print("Heads")
    elif x == 1:
        print("Tails")

def banker_roulette():
    friends_list = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
    friend = random.choice(friends_list)
    print(friend)

def nested_lists():
    fruits = ["Strawberries", "Bannana", "Grapes"]
    vegetables = ["Carrots", "Celery", "Potatoes"]
    produce = [fruits, vegetables]
    print(produce[1][1])

def rock_paper_scissors():
    choice = int(input("What do you do choose? Type 0 for Rock, 1 for Paper, "
          "2 for Scissors: "))
    computer_choice = random.randint(0,2)
    names = ["Rock", "Paper", "Scissors"]
    print(f"Computer chose: {names[computer_choice]}")
    #You could use a lof of if and elif statements but this is better
    beats = {0: 2, 1: 0, 2: 1}  # Rock beats Scissors, Paper beats Rock, Scissors beats Paper
    # Calculate outcome
    if choice >= 3 or choice < 0:
        print("You chose a wrong choice")
    elif choice == computer_choice:
        print("It's a draw!")
    elif beats[choice] == computer_choice:
        print("You win!")
    else:
        print("You lose :(")




if __name__ == "__main__":
    rock_paper_scissors()