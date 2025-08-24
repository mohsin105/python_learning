import random


def get_choices():
    player_choice=input("Enter a choice (rock,paper, scissor: ")
    choice_list=["rock","paper","scissor"]
    computer_choice=random.choice(choice_list)

    choices={"player":player_choice,"computer":computer_choice}
    return choices

# response=get_choices()
# print(response)

def check_win(player, computer):
    print(f"Your choice {player}, computer choice: {computer}")
    
    if player==computer:
        return "It's a Tie!!"
    
    if player=="rock":
        if computer=="paper":
            return "Paper Covers rock. You Lose"
        else:
            return "Rock Smashes Scissors. You win!!"
    
    elif player=="paper":
        if computer=="rock":
            return "Paper Covers rock. You Win"
        elif computer=="scissor":
            return "Scissors Cuts Paper. You Lose"
    
    elif player=="scissor":
        if computer=="rock":
            return "Rock Smashes Scissors. You Lose" 
        elif computer=="paper":
            return "Scissors Cuts Paper. You Win!!"

choices=get_choices()
answer=check_win(choices["player"],choices["computer"])
print(answer)