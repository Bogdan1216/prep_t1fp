from functions import *

def help():
    print("COMMANDS")
    print("add <product_name> <quantity> <item_price>")
    print("remove <product_name>")
    print("list all->lists all the products")
    print("list total-> lists the total value of the products")

def show(warehouse):
    for product in warehouse:
        print(product)




def run_ui():
    warehouse = [
        create_product("Napkins_Pack", 12, 200),
        create_product("Notebook", 8, 200),
        create_product("Tape", 15, 200),
        create_product("Laptop", 12, 200)
    ]

    print("WAREHOUSE MANAGER")
    print("Type 'help' for commands")

    while True:
        cmd = input(">").strip()
        if cmd == "exit":
            print("Bye")
            break
        if cmd == "help":
            help()
            continue
        try:
            parts = cmd.split()
            if parts[0] == "add":
                if len(parts) != 4:
                    print( "ERROR:add <product_name> <item_price> <quantity> ")
                quantity = int(parts[3])
                name = parts[1]
                price = int(parts[3])
                warehouse = add_product(name, price, quantity, warehouse)
                print("Ok")
            elif parts[0] == "remove":

                if len(parts) != 2:
                    print("ERROR: remove <product_name>")
                name = parts[1]
                warehouse = remove_product(name, warehouse)
            elif parts[0] == "list":
                if len(parts) != 2:
                    print("ERROR: list <all|total>")
                if parts[1] == "all":
                    show(list_all(warehouse))
                elif parts[1] == "total":
                    print(list_total(warehouse))
                else:
                    print("Unknown command for list")
            else:
                print("Unknown command")
        except Exception as e:
            print("Error:", e)
