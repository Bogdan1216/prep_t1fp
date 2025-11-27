


def create_product(name,price,quantity):
    return {
        "name":name,
        "price":price,
        "quantity":quantity
    }

def validate_product(price,quantity):
    '''
    This function validates a product
    :param price: must be a positive integer
    :param quantity: must be a positive integer
    '''

    if  quantity < 0 or not isinstance(quantity,int):
        raise ValueError("Must be an positive integer ")

    if  price < 0 or not isinstance(price,int):
        raise ValueError("Must be an positive integer ")

def add_product(name,price,quantity,warehouse):
    '''
    This function adds a product to the warehouse
    returns a new list
    '''
    validate_product(price, quantity)
    new=create_product(name,price,quantity)
    new_list=warehouse.copy()
    new_list.append(new)
    return new_list

def remove_product(name,warehouse):
    '''
    This function removes a product by name
    returns a new list
    '''
    result=[]
    found=False
    for product in warehouse:
        if product["name"]== name:
            found=True
        else:
            result.append(product)
    if found :
        return result
    else:
        m="The product was not found "
        return m,warehouse

def list_all(warehosue):
    if not warehosue:
        return "Empty warehouse"
    return warehosue

def list_total(warehouse):
    total=0
    for product in warehouse:
        total+=product["price"]*product["quantity"]
    return total




