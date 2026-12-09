def clear():
    print("\033[H\033[J", end="")
def items():
    itemx = {
        "C1":
        {
            "Name": "Crisps 1",
            "Cost": 0.5
        },
        "C2":
        {
            "Name": "Crisps 2",
            "Cost": 0.5
        },
        "C3":
        {
            "Name": "Chocolate 1",
            "Cost": 0.75
        },
        "C4":
        {
            "Name": "Chocolate 2",
            "Cost": 0.80
        },
        "S1":
        {
            "Name": "Sweets 1",
            "Cost": 0.40
        },
        "S2":
        {
            "Name": "Sweets 2",
            "Cost": 0.60
        },
        "S3":
        {
            "Name": "Sandwich 1",
            "Cost": 1.20
        },
        "S4":
        {
            "Name": "Sandwich 2",
            "Cost": 1.40
        },
        "D1":
        {
            "Name": "Drink 1",
            "Cost": 0.95
        },
        "D2":
        {
            "Name": "Drink 2",
            "Cost": 1.50
        }}
    
    return itemx

def coins():
    coins = {"1p" : 0.01,
            "2p" : 0.02,
            "5p" : 0.05,
            "10p" : 0.10,
            "20p" : 0.20,
            "50p" : 0.50,
            "£1" : 1.00,
            "£2" : 2.00}
    return coins

def selection():
    options = items()
    select = None
    valid = False
    for i in options:
        print(f"Name: {options[i]["Name"]}, {i}")
    while select == None:
        try:
            tmp = input("Enter your desired item: ")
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
    return options[f"{select}"]["Cost"]

