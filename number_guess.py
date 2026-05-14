import random
secret=random.randint(1,50)
print(" guess a random number ")
at=0
while(True):
    num=int(input(" write ur guessed number : "))
    at+=1
    if(num<secret):
        print(" too low!!")
    elif num>secret:
        print(" too high!!")
    elif num==secret:
        print(f"u guessed the number in {at} attempt")
        break
    else:
        pass
               