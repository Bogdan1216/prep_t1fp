from airport.functions import *



def menu_print():

    print("AIRPORT MENU")
    print("1.Add flight")
    print("2.Remove flight")
    print("3.View flights from a city")
    print("4.Increase duration for a flight")
    print("0.Exit")



def ui_add_flight(flights):
    code=input("Enter flight code: ")
    duration=int(input("Enter duration: "))
    departure_city=input("Enter departure city: ")
    destination_city=input("Enter destination city: ")

    add=add_new_flight(flights,code,duration,departure_city,destination_city)

    if add:
        print("Flight added")
    else:
        print("Flight not added:Invalid flight data")



def ui_delete_flight(flights):
    code=input("Enter flight code: ")
    delete=delete_flight(flights,code)
    if delete:
        print("Flight deleted")
    else:
        print("Flight not found")



def ui_view_flights(flights):
    departure_city=input("Enter departure city: ")
    result=get_flights_departure(flights,departure_city)

    for flight in result:
        print(flight)

def ui_increase_flight(flights):
    departure_city=input("Enter departure city: ")
    minutes=int(input("Enter minutes: "))

    increase=increase_duration(flights,departure_city,minutes)
    if increase:
        print("Flight increased")
    else:
        print("Flight not increased: Minutes not in range or no flights found ")


def ui_main():
    flights=initial_flights()
    while True:
        menu_print()
        cmd=input("Enter command: ")
        if cmd == "1":
            ui_add_flight(flights)
        elif cmd == "2":
            ui_delete_flight(flights)
        elif cmd == "3":
            ui_view_flights(flights)
        elif cmd == "4":
            ui_increase_flight(flights)
        elif cmd == "0":
            print("Bye")
            break
        else:
            print("invalid command")




