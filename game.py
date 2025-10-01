import random               #Create random number for it's game
num=random.randint(1,20)    #randint is a function 1,20 is a parameter 1 is start 20 stop create random number on 1 to 20
tries=0
while True:                 #Infinite loop
    guess=int(input("Please enter 1 to 20 number and let's check your lucky number : "))
    if guess==num:
        tries+=1
        print(f"Congrats you are guessed right number")
        print(f"You tried {tries} times")
        break
    elif guess>num:
        print("You Guessed Wrong number but you guessed little higher number")
        tries+=1
    elif guess<num:
        print("You Guessed Wrong number but you guessed little lower number")
        tries+=1
    else:
        print("You enterd wrong number")
        tries+=1
        