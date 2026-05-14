#string functions along with module
    # 1.str.lower()
    # 2.str.upper()
    # 3.str.find()
    # 4.str.replace()
    # 5.str.split()
    # 6.string slicing
    # 7." ".join(multiple string)

# import string
    # 1.string.ascii_letters
    # 2.string.ascii_uppercase
    # 3.string.ascii_lowercase
    # 4.string.digits
    # 5.string.hexdigits
    # 6.string_punctuation
shop_list=[]

def add():
    item=input("choose an item : ")
    quantity=int(input("how much quantity : "))
    shop_list.append({"item":item,'quantity':quantity})
    print(" new item added successfully ")

def view():
    try:
        print(" your required item is \n")
        for i,item in enumerate(shop_list,1):
            print(f"{i}:{item}")
    except Exception as e:
        print(f"something invalid {e}")
    else:
        print(" your item has been viewed above\n")

def update():
    print("now u can update\n")
    idx=int(input("choose the nth item : \n"))-1
    new=int(input("new quantity- "))
    try:
        shop_list[idx]['quantity']=new
    except:
        print("some invalid")
    else:
        print(" ya updated successfully ")

def remove():
    try:
        idx=int(input("the item to be deleted "))-1
        shop_list.pop(idx)
        print(" ya deleted successfully : ")
    except:
        print(f" something invalid")


def sorting():
    shop_list.sort(key=lambda x:x['quantity'])
    print("sorted already")


while(True):
    print("here  are the followings")
    print("1.To add items in shp list\n"\
          "2.To view the item with quantity\n"\
          "3.To update the quantity of the item\n"\
          "4.To remove thye item once purchased\n"\
          "5.sort the list alphabatically or by quantity"
          )
    select=int(input(" select onre of the number above: "))
    if select==1:
        add()
    elif select==2:
        view()    
    elif select==3:
        update()
    elif select==4:
        remove()
    elif select==5:
        sorting()
    else:
        print("invalid!!")
    
      

       