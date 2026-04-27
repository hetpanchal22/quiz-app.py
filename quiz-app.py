import random

def quiz():
    point = 0
    que = ["Which planet in our solar system is known as the ""Red Planet""?","What is the chemical symbol for the element Gold?","Who painted the ""Mona Lisa""", "What is the largest mammal currently living on Earth?","Which country hosted the first-ever FIFA World Cup in 1930?"]
    answer = ["Mars", "Au", "Leonardo da Vinci","The Blue Whale","Uruguay"]

    print("Welcome to the Ultimate Quiz Game....")
    print("Game starting...")
    while True:
        try:
            userInput = int(input("Please Enter 1 for quiz, 2 for points, 3 for restarting the quiz, 4 for Quit "))
        except ValueError:
            print("Please enter correct value")
            continue
        if(userInput == 1 or userInput == 3):
            i = 0
            if(userInput == 3):
                print("restarting the game....")
                point = 0
            for i in range(0,len(que)):
                print(que[i])
                answerInput = input(f"Please Enter the answer: ")
                if(answerInput == answer[i]):
                    print("Bingo, the answer is correct, You scored 1 point")
                    point +=1
                else:
                    print("Wrong answer")
                break
        elif(userInput == 2):
            print(f"Your total points are: {point}")
        elif(userInput == 4):
            print("The quiz is ended...")
            break
        else:
            print("Please enter valid input")
        



quiz()
