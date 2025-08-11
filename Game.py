# import random
# choice = ['r','p','s']
# user_choice = input("Enter your choice:\n press r for Rock , p for paper, s for Scissor :\n")
# computer_choice = random.choice(choice)
# print("Computer choice is :",computer_choice)
# print("User choice is :",user_choice)
# if(computer_choice == user_choice):
#     print("This game is tie!")
# elif (user_choice == 'r' and computer_choice == 'p' ): 
#    print("You loose the game! ")
# elif (user_choice == 'r' and computer_choice == 's' ):
#    print("You win the game!")
# elif (user_choice == 'p' and computer_choice == 'r' ):
#    print("You win the game!")
# elif (user_choice == 'p' and computer_choice == 's' ):
#    print("You loose the game!")
# elif (user_choice == 's' and computer_choice == 'r' ):
#    print("You loose the game!")
# elif (user_choice == 's' and computer_choice == 'p' ):
#    print("You win the game!")

import random
def playTime():
    print("Welcome to fun game: Rock Paper Scissor !")
    while True:
        playGame = int(input("Enter 1 for play and 0 for quit the game: "))
        if playGame == 1 :
            choice = ['r','p','s']
            User_choice = input("Enter your choice : press r for Rock ,p for Paper ,s for Scissor : ")
            # choose = random.shuffle(choice)
            # print(choice)
            computer_choice = random.choice(choice)
            print("Computer choice is : ",computer_choice)
            print("User choice is :" ,User_choice)
            if(User_choice == computer_choice):
                print("This game is tie! Play again ...")
            elif (User_choice == 'r'):
                if(User_choice == 'r' and computer_choice == 's'):
                    print("You win the game! Play again...")
                elif(User_choice == 'r' and computer_choice == 'p'):
                    print("You loose the game! Play again...")
            elif (User_choice == 'p'):
                if(User_choice == 'p' and computer_choice == 's'):
                    print("You loose the game! Play again...")
                elif(User_choice == 'p' and computer_choice == 'r'):
                    print("You win the game! Play again...")
            elif (User_choice == 's'):
                if(User_choice == 's' and computer_choice == 'r'):
                    print("You loose the game! Play again...")
                elif(User_choice == 's' and computer_choice == 'p'):
                    print("You win the game! Play again...")
            else:
                print("Invalid choice!Try again... ") 
        if playGame == 0:
           break        
playTime()                       
                    

                        








        



    
