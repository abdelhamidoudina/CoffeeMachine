MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.1,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money"  : 0
}

from  art import dd


def formatt(re):
    water = re["water"]
    milk  = re["milk"]
    coffee = re["coffee"]
    money   = re["money"]
    return f"water: {water}ml\nmilk: {milk}ml\ncoffee: {coffee}ml\nmoney: {money}$\n"





game = True
while game:
    asking = (input("What would you like? (espresso/latte/cappuccino):").lower())
    if asking == "report":
        print(formatt(resources))
    elif asking == "off":
        game = False
    if resources["water"] == 0  :
        print(dd)
        game = False


    if asking == "espresso":
        if resources["water"] >= 50 and resources["coffee"] >= 18:

            m = float(input("Give me 1.5$ to get espresso : "))
            if m == 1.5:
                resources["water"] -= 50
                resources["coffee"] -= 18
                resources["money"]  += 1.5
                print(f"this is the espresso ☕️ enjoy.")
            elif m > 1.5:
                d = m - 1.5
                resources["water"] -= 50
                resources["coffee"] -= 18
                resources["money"]  += 1.5
                print(f"this is the espresso ☕️ enjoy your ba9i is {d}.")
            else:
                print(f"the Money {m} is not enough.")


        else:
            print("Sorry, not enough resources to make espresso.")


    elif asking == "latte":
        if resources["water"] >= 200 and resources["coffee"] >= 24 and resources["milk"] >= 150:
            m = float(input("Give me 2.5$ to get latte : "))
            if m == 2.5  :
                resources["water"] -= 200
                resources["milk"]  -= 150
                resources["coffee"] -= 24
                resources["money"] += 2.5
                print(f"this is the latte ☕️ enjoy.")
            elif m > 2.5 :
                d = m - 2.5
                resources["water"] -= 200
                resources["milk"] -= 150
                resources["coffee"] -= 24
                resources["money"] += 2.5
                print(f"this is the latte ☕️ enjoy , lba9i is {d}.")
            else:
                print(f"the Money {m} is not enough.")
        else:
            print("Sorry, not enough resources to make latte .")


    elif asking == "cappuccino":
        if resources["water"] >= 250 and resources["coffee"] >= 24 and resources["milk"] >= 100:
            m = float(input("Give me 3.1$ to get cappuccino : "))
            if m == 3.1:
                resources["water"] -= 250
                resources["coffee"] -= 24
                resources["milk"] -= 100
                resources["money"] += 3.1
                print(f"this is the cappuccino ☕️ enjoy.")
            elif m > 3.1:
                d = m - 3.1
                resources["water"] -= 250
                resources["coffee"] -=24
                resources["milk"] -=  100
                resources["money"] += 3.1
                print(f"this is the cappuccino ☕️ enjoy your ba9i is {d}.")
            else:
                print(f"the Money {m} is not enough.")
        else:
            print("Sorry, not enough resources to make cappuccinooo .")



