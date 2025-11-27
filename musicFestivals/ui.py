from functions import *

def menu_print():
    print("MUSIC FESTIVALS MENU")
    print("1. Add festival")
    print("2. Show festivals by season")
    print("3. Show festivals where an artist performs")
    print("0. Exit")


def ui_add_festival(festivals):
    name=input("Festival name:")
    month=int(input("Festival month:"))
    cost=int(input("Ticket cost:"))
    artist_list=input("Artists(separate by comma):")

    artists=artist_list.split(",")

    ok=add_new_festival(festivals,name,month,cost,artists)

    if ok:
        print("Festival added!")
    else:
        print("Error:Festival not added!!!!")



def ui_show_festival_season(festivals):
    season=input("Season(Winter/Spring/Summer/Autumn):")
    res=show_festivals_season(festivals,season)

    if len(res) == 0:
        print("No festival in this season")
    else:
        for festival in res:
            print(festival)

def ui_show_festival_artist(festivals):
    artist=input("Artist name:")
    res=show_festivals_artist(festivals,artist)

    if len(res) == 0:
        print("No festival with this artist")
    else:
        for festival in res:
            print(festival)

def start_ui():
    festivals=initial_festivals()
    while True:
        menu_print()
        op=input("Enter option:")
        if op == "1":
            ui_add_festival(festivals)
        elif op=="2":
            ui_show_festival_season(festivals)
        elif op=="3":
            ui_show_festival_artist(festivals)
        elif op=="0":
            print("Bye!")
            break
        else :
            print("Invalid Option")