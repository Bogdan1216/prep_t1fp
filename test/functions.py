#
# Functions section
#
def create_coffe(name,county_origin,price):
    '''
    This function creates a coffe
    :param name: string
    :param county_origin: string
    :param price: int
    :return:
    '''
    return {
        "name":name,
        "county_origin":county_origin,
        "price":price
    }

def validate_price(price):
    '''
    This function check if the proice  is an integer greater than 0
    :param price:
    :return:
    '''
    if price < 0 or not isinstance(price,int):
        raise Exception("The price must be an integer greater than 0")



def add_coffe(coffee,name,country_origin,price):
    '''
    This fucntion adds a coffe
    :param coffee:list
    :param name: string
    :param country_origin: string
    :param price: int
    '''
    validate_price(price)
    new_coffe=create_coffe(name,country_origin,price)
    coffee.append(new_coffe)


def sort_coffe(coffee,country_origin,price):
    '''
    This function sorts the coffees by country origin and price
    :param coffee:
    :param country_origin:
    :param price:
    :return:
    '''
    new_list=coffee.copy()
    #new_list.sort(key=lambda x: x["country_origin"])
    #new_list.sort(key=lambda x: x["price"])
    return new_list


def filter_coffe(coffee,country_origin,price):
    '''
    this function filters coffees based on country of origin and price
    :param coffee:list
    :param country_origin:string
    :param price:int
    :return:
    '''
    result=[]
    for c in coffee:
        if c["county_origin"] == country_origin:
            if c["price"] <= price:
                result.append(c)
    return result

def filter_coffe_price(coffee,price):
    '''
    This function filters coffe based on prices
    :param coffee:
    :param price:
    :return:
    '''
    result = []
    for c in coffee:
        if c["price"] <= price:
            result.append(c)
    return result

def filter_coffe_origin(coffee,country_origin):
    '''
     This function filters coffe based on the origin
    :param coffee:
    :param country_origin:
    :return:
    '''
    result=[]
    for c in coffee:
        if c["country_origin"] == country_origin:
            result.append(c)
    return result

def delete_coffees_from_country(coffee,country_origin):
    '''
    This function deletes the coffees originating from a given contry
    :param coffee: list
    :param country_origin: string
    :return:
    '''
    result=[]
    for c in coffee:
        if c["county_origin"] != country_origin:
            result.append(c)
    return result


def initial_coffee():
    return [
        create_coffe("cafea1","France",100),
        create_coffe("cafea2","Romania",200),
        create_coffe("cafea3","UK",300),
        create_coffe("cafea4","USA",100),
        create_coffe("cafea5","Brazil",800)
    ]



