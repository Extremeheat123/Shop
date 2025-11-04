print("Welcome! Please buy anything you like from here!")
print("")
cart=[]
loop=False
while not loop:
    buy=input("Meat. Crisps. Vegetables. Bandage.").upper()
    print("")
    if buy=="MEAT":
        print("Meat was added to your cart!")
        print("")
        cart.append("Meat")
        ask=input("Would you like to buy more? (Y/N)").upper()
        print("")
        if ask=="Y" or ask=="YES":
            print("Ok!")
            print("")
        elif ask=="N" or ask=="NO":
            print("Ok!")
            print("")
            loop=True
        else:
            print("Please say (Y/N)")
            print("")
    elif buy=="CRISPS":
        print("Crisps were added to your cart!")
        print("")
        cart.append("Crisps")
        ask=input("Would you like to buy more? (Y/N)").upper()
        print("")
        if ask=="Y" or ask=="YES":
            print("Ok!")
            print("")
        elif ask=="N" or ask=="NO":
            print("Ok!")
            print("")
            loop=True
        else:
            print("Please say (Y/N)")
            print("")
    elif buy=="VEGETABLES":
        print("Vegetables were added to your cart!")
        print("")
        cart.append("Vegetables")
        ask=input("Would you like to buy more? (Y/N)").upper()
        print("")
        if ask=="Y" or ask=="YES":
            print("Ok!")
            print("")
        elif ask=="N" or ask=="NO":
            print("Ok!")
            print("")
            loop=True
        else:
            print("Please say (Y/N)")
            print("")
    elif buy=="BANDAGE":
        print("Bandage was added to your cart!")
        print("")
        cart.append("Bandage")
        ask=input("Would you like to buy more? (Y/N)").upper()
        print("")
        if ask=="Y" or ask=="YES":
            print("Ok!")
            print("")
        elif ask=="N" or ask=="NO":
            print("Ok!")
            print("")
            loop=True
        else:
            print("Please say (Y/N)")
            print("")
    else:
        print("Please choose something that is in this list...")
        print("")
print(cart)
print("")
print("Have a nice day!")
print("")

