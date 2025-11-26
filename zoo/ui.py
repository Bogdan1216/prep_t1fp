from functions import *



def print_menu():
    print("WELCOME TO THE ZOO")
    print("1.Add an animal")
    print("2.Modify the type of a given animal")
    print("3.Modify the type of a given species")
    print("4.Show all animals with a given type")
    print("0.Exit")


def ui_add_animals(animals):
    code =input("Enter code: ")
    name = input("Enter name: ")
    type= input("Enter type: ")
    species = input("Enter species: ")

    try:
        add_animals(animals,code,name,type,species)
        print("Animals added")
    except Exception as e:
        print("ERROR:",e)

def ui_modify_type(animals):
    code =input("Enter code: ")
    new_type = input("Enter new type: ")

    ok=modify_type(animals,code,new_type)
    if ok:
        print("Type modified")
    else:
        print("Not found")



def ui_modify_species(animals):
    species = input("Enter species: ")
    new_type = input("Enter new type: ")

    ok=modify_species(animals,species,new_type)
    if ok:
        print("Species modified")
    else:
        print("Not changed")



def ui_show_animals_with_a_given_type(animals):
    type = input("Enter type: ")
    result=show_animals_with_given_type(animals,type)
    for animal in result:
        print(animal)


def main_ui():

    animals = [
        create_animal_colection("Z01", "Alex", "herbivore", "zebra"),
        create_animal_colection("Z02", "Marty", "herbivore", "zebra"),
        create_animal_colection("L01", "Simba", "carnivore", "lion"),
        create_animal_colection("E01", "Dumbo", "herbivore", "elephant"),
        create_animal_colection("T01", "Rocky", "carnivore", "tiger")
    ]

    while True:
        print_menu()
        cmd=input("Enter command: ")
        if cmd == "1":
            ui_add_animals(animals)
        elif cmd == "2":
            ui_modify_type(animals)
        elif cmd == "3":
            ui_modify_species(animals)
        elif cmd == "4":
            ui_show_animals_with_a_given_type(animals)
        elif cmd == "0":
            print("Bye")
            break
        else:
            print("Invalid command")



