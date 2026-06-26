print("Welcome to Who wants to be millionaire!")
print("Answer correct and win prizes")
print("Lets play the game.....")

questions = [
    ["Who is Shah Rukh khan?","Actor","Plumber","Cricketer","Wrestler",1],
    ["What is the capital of India","New Delhi", "Uttar Pradesh","Maharastra","Rajasthan",1],
    ["What is the smallest city in the world?","Armenia","San Marino","Vatican City","Monaco",3],
    ["What is the square root of 49?","8","7","9","5",2],
    ["Which planet is known as Red Planet?","Earth","Venus","Jupiter","Mars",4],
    ["Which Ocean is the largest?","Indian Ocean","Atlantic Ocean","Pacific Ocean","Arctic Ocean",3],
    ["Who is known as Father of Indian Constitution?","Mahatma Gandhi","B.R Ambedkar","Jawaharlal Nehru","Sardar Patel",2],
    ["Which is longest river in the world?","Amazon","Nile","Ganga","Yangtze",2],
    ["Who discovered gravity?","Albert Einstein","Galileo Galilei","Nikola Tesla","Isaac Newton",4],
    ["Which contry is known as Rising Sun?","China","Japan","Thailand","South Korea",2],
    ["How many continents are there is the world?","5","6","8","7",4]
]   

prizes = [10000,20000,30000,50000,70000,80000,90000,100000,200000,300000,500000]
i = 0
for question in questions:
    print(question[0])
    print(f"a.{question[1]}")
    print(f"b.{question[2]}")
    print(f"c.{question[3]}")
    print(f"d.{question[4]}")


    a = (input("Enter your answer.1 for a, 2 for b, 3 for c, 4 for d")) 
    if a =="q":
      print(f"you quit the game")
      break   
    elif (question[5]==int(a)):
     print("Your answer is correct")
  
    else:
     print(f"Incorrect answer ,the correct answer is {question[question[5]]}")
     print("Better luck next time")
     break 
    print(f"you won {prizes[i]}")
    i +=1




    



