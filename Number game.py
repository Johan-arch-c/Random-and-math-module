import randomh
playing=True
number=str(random.randint(10,20))
print("I will generate a number frm 10 to 20 and you have to guess the the number oner didt at a time")
print("the game ends when you get one hero!")
while playing:
    guess=input("give me your best guess! \n")
    if number==guess:
        print("you win the game")
        print("the number was",number)
        break
    else:
        print("your guess is'nt quite right try again. \n")