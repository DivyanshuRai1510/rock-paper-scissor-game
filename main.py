#  A game has to made of rock paper where player in the following 
#   - when he is rock and opponent is scissor
#   - when he is scissor and opponent is paper
#   - when he is paper and opponent is rock

# ** - in other conditions it loses.

import random
def choice():
    print("\n\n")
    user_choice=input("Please choose from [rock ,paper or scissor]:- ")

    item_list=["rock","paper","scissor"]

    computer_choice=random.choice(item_list)   #random fnx uses randomly any value form given list/values.

    if user_choice == "paper":
        if computer_choice=="paper":
            print(f"Computer choice is {computer_choice}.")
            print("It's a draw as a paper can't do anything about another paper😅!")

        elif computer_choice=="rock":
            print(f"Computer choice is {computer_choice}.")
            print("You win!😎 as paper overlaps rock. Computer lose!")
        else:
             print(f"Computer choice is {computer_choice}.")
             print("Computer wins!😞 as scissor cuts the paper. You lose!")

    if user_choice == 'rock':
            if computer_choice=='paper':
                print(f"Computer choice is {computer_choice}.")
                print("Computer wins!😞 as paper overlaps rock. You lose!")         
    
            elif computer_choice=='rock':
                print(f"Computer choice is {computer_choice}.")
                print("It's a draw as a rock can't do anything about another rock 😅!")
            else:
                 print(f"Computer choice is {computer_choice}.")
                 print("You win!😎 as rock breaks the scissors. Computer lose!")  

    if user_choice == "scissor":
            if computer_choice=="rock":
                print(f"Computer choice is {computer_choice}.")
                print("Computer wins!😞 as rock breaks the scissors. You lose!")      
                         
    
            elif computer_choice=="paper":
                print(f"Computer choice is {computer_choice}.")
                print("You win!😎 as scissor cuts the paper. Computer lose!")         

            else:
                 print(f"Computer choice is {computer_choice}.")
                 print("It's a draw as a scissor can't do anything about another scissor! 😅")

   # asking user if he/ she wants to play again:

    new_game=input("Want to play another round[for YES-Y / for NO -N]:- ")
    if new_game=='Y':
         choice()

    elif new_game=='N':
         return print("Thanks for playing with us!😊")  
    else :
         return print("wrong input! Although Thanks for playing with us!😊 we are closing this game. Please re-run to play again.")  
           
choice()

