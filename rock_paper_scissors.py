import random
moves = ["rock", "paper", "scissors"]
def rock_paper_scissors(player_move):
    Computer = random.choice(moves)
    if player_move == Computer: 
        print ("Computer chose: " , Computer) 
        print ("IT'S A DRAW!")
    elif (player_move == 'rock'):
        if (Computer == 'scissors'):
             print ("Computer chose: " , Computer)
             print ("ROCK CRUSHES SCISSORS.")
             print ("CONGRATULATIONS! YOU WIN :)")
        elif (Computer == 'paper'):
             print ("Computer chose: " , Computer)
             print ("PAPER COVERS ROCK.")
             print ("SORRY! YOU LOSE :(")

    elif (player_move == 'paper'):
        if (Computer == 'scissors'):
             print ("Computer chose: " , Computer)
             print ("SCISSORS CUT PAPER.")
             print ("SORRY! YOU LOSE :(")
        elif (Computer == 'rock'):
             print ("Computer chose: " , Computer)
             print ("PAPER COVERS ROCK.")
             print ("CONGRATULATIONS! YOU WIN :)") 

    elif (player_move == 'scissors'):
        if (Computer == 'paper'):
             print ("Computer chose: " , Computer)
             print ("SCISSORS CUT PAPER.")
             print ("CONGRATULATIONS! YOU WIN :)")
        elif (Computer == 'rock'):
             print ("Computer chose: " , Computer)
             print ("ROCK CRUSHES SCISSORS.")
             print ("SORRY! YOU LOSE :(")                 
    
    else:
        print ("Invalid Move!")   

Choice = input("Enter your move(rock, scissors, paper) or 'end' to exit game: ").replace(" " , "").lower()
while (Choice != "end"):
    rock_paper_scissors(Choice)
    Choice = input("Enter your move(rock, scissors, paper) or 'end' to exit game: ").replace(" " , "").lower()

print ("GAME OVER! THANKS FOR PLAYING :)")

    