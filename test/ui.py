#
# User interface section
#
from functions import *

def menu_print():
    print("COFFEE SHOP")
    print("1.Add coffee")
    print("2.Display all coffees")
    print("3.Filter coffees")
    print("4.Delete coffees")
    print("0.Exit")


def ui_add_coffe(coffee):
    c_name=input("Enter coffee name:")
    country=input("Enter country of origin:")
    price=input("Enter the price of the coffe:")

    try:
        add_coffe(coffee,c_name,country,price)
        print("Coffee Added")
    except Exception as e:
        print("ERROR:",e)


def ui_display_coffe(coffee):
    country=input("Enter country of origin:")
    price=int(input("Enter the price of the coffe:"))

    res=sort_coffe(coffee,country,price)
    for c in res:
        print(c)


def ui_filter_coffee(coffee):
    country=input("Enter the country of origin")
    price=int(input("Enter price:"))

    if not price:
        res=filter_coffe_origin(coffee,country)
    elif not country:
        res=filter_coffe_price(coffee,price)
    else:
        res=filter_coffe(coffee,country,price)

    for c in res:
        print(c)

def ui_delete(coffee):
    country=input("Enter the country of origin")
    res=delete_coffees_from_country(coffee,country)
    for c in res:
        print(c)
def run_ui():
    coffee=initial_coffee()
    while True:
        menu_print()
        choice=input("Enter you choice:")
        if choice=="1":
            ui_add_coffe(coffee)
        elif choice=="2":
            ui_display_coffe(coffee)
        elif choice=="3":
            ui_filter_coffee(coffee)
        elif choice=="4":
            ui_delete(coffee)
        elif choice=="0":
             print("Bye")
             break
        else:
            print("Invalid choice")


if __name__=="__main__":
    run_ui()

