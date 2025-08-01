import random
name=(input("enter your username"))
print("welcome {} you have to guess a number from 1 to 100 ".format(name))
comp_guess=random.randint(0,100)
if comp_guess%2==0:
    print("The number the computer has guessed is an even number ")
else:
    print("The number the computer has guessed is an odd number ")
chance=1
guess=False
while chance<=6:
    user_guess=int(input("Please guess your number this is chance no. {} ".format(chance)))
    if user_guess>comp_guess:
        print("you number is to high")
    elif user_guess<comp_guess:
        print("you number is toooo low!")
    else:
        print("yuo have guessed to the nnumber right!!!!!!!!!!!!!!!!!!!!!!!")
        guess=True
    chance=chance+1

if guess==False:
    print("you have the worlds hope")
    print("The number computer had guessed was ",comp_guess)
   