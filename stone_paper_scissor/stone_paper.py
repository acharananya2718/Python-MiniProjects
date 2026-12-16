'''
-1 for stone
0 for paper 
1 for pencil
2 for scissor

'''
import random
num=random.choice([-1,0,1,2])
enemy=num
dict={
    "st":-1,
    "pa":0,
    "pe":1,
    "sc":2
}
reversedict={
    -1:"stone",
    0: "paper",
    1:"pencil",
    2:"scissor"
}
youstr=input("Enter your choice\n1.st for stone\n2.pa for paper\n3.pe for pencil\n4.sc for scissor\n")
you=dict[youstr]
print(f"you chose {reversedict.get(you)}")
print(f"enemy chose {reversedict.get(enemy)}")

if(you==enemy):
    print("Draw!!")
else:
    if(you==-1 and enemy==0):
        print("you lose😭😭")  
    elif(you==-1 and enemy==1):
        print("you Win😍😍")     
    elif(you==-1 and enemy==2):
        print("you Win😍😍")     
    elif(you==0 and enemy==-1):
        print("you Win😍😍")     
    elif(you==0 and enemy==1):
        print("you lose😭😭")     
    elif(you==0 and enemy==2):
        print("you lose😭😭")     
    elif(you==1 and enemy==-1):
        print("you lose😭😭")     
    elif(you==1 and enemy==0):
        print("you Win😍😍")     
    elif(you==1 and enemy==2):
        print("you lose😭😭")     
    elif(you==2 and enemy==-1):
        print("you lose😭😭")     
    elif(you==2 and enemy==0):
        print("you Win😍😍")     
    elif(you==2 and enemy==1):
        print("you Win😍😍") 
    else:
        print("something is wrong!!")        
