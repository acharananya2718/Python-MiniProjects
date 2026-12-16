'''
1 for snake
-1 for water
0 for gun

'''
import random

num = random.choice([-1, 0, 1])


computer=num
youstr=input("enter your choice:")
youDict={
    "s":1,
    "w": -1,
    "g":0
    }
reverseDict={
    1:"s",
    -1:"w",
    0:"g"
}
you=youDict[youstr]
print("You chose",reverseDict.get(you))
print("Computer chose",reverseDict.get(computer))
if(computer==you):
    print("draw!")
else:    
    if(computer==-1 and you==1):
        print("you win!")
    elif(computer==-1 and you==0):
        print("you lose!")
    elif(computer==1 and you==0):
        print("you win!")
    elif(computer==1 and you==-1):
        print("you lose!")
    elif(computer==0 and you==1):
        print("you lose!")
    elif(computer==0 and you==-1):
        print("you win!")
    else:
        print("something went wrong")    
            