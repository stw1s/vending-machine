import csv, os
from functions import *





passed = None

def selection():
    options = items()
    select = None
    valid = False
    for i in options:
        print(f"Name: {options[i]["Name"]}, {i}")
    while select == None:
        try:
            tmp = input("Enter your desired item: ").capitalize()
            options[f"{tmp}"]
        except:
            print("Oops, try again")
        else:
            if len(tmp) > 2 or len(tmp) < 2:
                print("Oops, try again")
            else:
                for j in options:
                    if j == tmp:
                        valid = True
                if valid == True:
                    select = tmp
                else:
                    print("Oops, try again")
    clear()
    return options[f"{select}"]["Cost"], options[f"{select}"]["Name"]

def payment(price):
    balance = 0
    pennies = coins()
    print(f"The price of that item is £{price:.2f}")
    contin = input("Do you wish to continue Y/N: ")
    if contin == "N":
        if passed == True:
                finished()
        os.abort()
    while True:
        print(f"Current Balance £{balance:.2f}\nCost: {price:.2f}")
        for i, val in enumerate(pennies.keys()):
            print(f"{i+1}: {val}")
        try:
            addcoin = int(input("Enter in 1-8, 0 to exit: ")-1)
        except:
            print("Oops invalid input")
        else:
            match addcoin:
                case 0:
                    balance += 0.01
                case 1:
                    balance += 0.02
                case 2:
                    balance += 0.05
                case 3:
                    balance += 0.10
                case 4:
                    balance += 0.20
                case 5:
                    balance += 0.50
                case 6:
                    balance += 1.00
                case 7:
                    balance += 2.00
                case -1:
                    if not balance >= price:
                        print("Too little cash, ejecting current balance!")
                        if passed == True:
                            finished()
                        else:
                            os.abort()
                        balance = 0
                        input("press any button to continue")
                    elif balance >= price:
                        return balance

def ordersum():
    with open("order.txt", "r") as f:
        orders = f.readlines()
        for i in range(len(orders)):
            tmp = orders[i]
            tmp = str(tmp)
            tmp = tmp[:-1]
            recipt.append(tmp.split(","))
    return recipt

def dispensory(balance, itemname, price):
    print(f"Now dispensing {itemname}")
    if balance > price:
        print(f"Change: {round(balance - price, 2):.2f}")
    return

def finished():
    clear()
    balance = 0
    price = 0
    if len(recipt) > 1:
        print("Now Dispensing: ")
        for i in range(len(recipt)):
            itemname = str(f"\"{recipt[i][1]}\"")
            print(itemname)
            balance += float(recipt[i][0])
            price += float(recipt[i][2])
    else:
            itemname = str(f"\"{recipt[0][1]}\"")
            print(f"Dispensing item:\n{itemname}")
    if balance > price:
        print(f"Giving change: {(balance-price):.2f}")
    print("Have a good day ! :-)")    

if __name__ == '__main__':

    more = "Y"
    count = 0
    recipt = []
    price, itemname = selection()
    balance = payment(price)
    with open("order.txt", "w") as f:
        f.write(f"{balance},{itemname},{price}\n")
        f.close()
    passed = True
    while more == "Y":
        more = input("Y to add another item: ")
        if more == "Y":
            price, itemname = selection()
            balance = payment(price)
            with open("order.txt", "a") as f:
                f.write(f"{balance},{itemname},{price}\n")
                f.close()
        else:
            recipt = ordersum()



    finished()