def add(x,y):
    return (x+y)
def sub(x,y):
    return (x-y)
def mul(x,y):
    return (x*y)
def div(x,y):
    return (x/y)
def avg(x,y):
    return ((x+y)/2)


while(True):
    print(f" select one option of the followings : ")
    print("1:Addition\n" \
        "2:subtraction \n"\
        "3:multiplication\n"\
        "4:division\n"\
        "5:average\n"       
        )

    p=int(input(" write ur selection : "))
    x=int(input(" give 1st number : "))
    y=int(input(" give 2nd number : "))
    if(p==1):
        print(f" the result of {x}+{y} is {add(x,y)}")
    elif p==2:
        print(f" the result of {x}-{y} is {sub(x,y)}")
    elif p==3:
        print(f"  the result of {x}*{y} is {mul(x,y)}")
    elif p==4:
        try:
            div(x,y)
        except Exception as e:
            print(f"  u have typed a invalid number for the current operation {e}")
        else:
            print(f" the result of the {x}/{y} is {div(x,y)}")
    elif p==5:
        print(f" the result of ({x}+{y})/2 is {avg(x,y)}")
    else:
        print(f" type again")   