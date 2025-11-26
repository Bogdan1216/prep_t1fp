from operator import truediv


def  create_animal_colection(code,name,type,species):
    '''
    This function creates an animal colection
    :param code: e.g. ZO1
    :param name:e.g. Alex
    :param type:e.g. herbivore
    :param species: e.g. zebra
    :return: an animal colection
    '''
    return {
        'code': code,
        'name': name,
        'type': type,
        'species': species
    }

def get_code(animal):
    return animal['code']

def get_name(animal):
    return animal['name']

def get_type(animal):
    return animal['type']

def get_species(animal):
    return animal['species']

def set_type(animal,new_type):
    animal['type'] = new_type



def validate_animal(code,name,type,species):
    '''
    Ths function validates the animal
    '''
    if len(code) == 0 or len(name) == 0 or len(type) == 0 or len(species) == 0:
        return False
    else:
        return True



def add_animals(animals,code,name,type,species):
    '''
    This function adds animals or raises an exception
    '''

    if not validate_animal(code,name,type,species):
        raise Exception('Invalid animal data')

    for animal in animals:
        if get_code(animal) == code:
            raise Exception('Code already exists')

    animals.append(create_animal_colection(code,name,type,species))
    return True



def modify_type(animals,code,new_type):
    '''
    This function modifies the type of a given animal.
    The user will enter the code and the new type.

    '''
    for a in animals:
        if get_code(a) == code:
            set_type(a,new_type)
            return True
    return False


def modify_species(animals,species,new_type):
    '''
    This function modifies the type  of a species.
    The user will enter the species and the new type.
    '''

    if len(new_type) == 0:
        return False

    changed=False
    for a in animals:
        if get_species(a) == species:
            set_type(a, new_type)
            changed = True

    return changed



def show_animals_with_given_type(animals,type):
    result=[]

    for a in animals:
        if get_type(a) == type:
            result.append(a)

    return result






