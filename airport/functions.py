


def create_flight(code,duration,departure_city,destination_city):
    '''
    This function creates a new flight
    '''
    return {
        'code':code,
        'duration':duration,
        'departure_city':departure_city,
        'destination_city':destination_city
    }


def validate_flight(code,duration,departure_city,destination_city):
    '''
    This function checks if the flight is valid
    '''

    if len(code) < 3 or len(departure_city) < 3 or len(destination_city)<3:
        return False

    if duration < 20 or not isinstance(duration,int):
        return False

    return True

def add_new_flight(flights,code,duration,departure_city,destination_city):
    '''

    This function adds a new flight

    param code: e.g. OB3002
    param duration: e.g. 45
    param departure_city: e.g. Cluj
    param destination_city: e.g. London
    '''

    if validate_flight(code,duration,departure_city,destination_city):
        flight=create_flight(code,duration,departure_city,destination_city)
        flights.append(flight)
        return True
    else:
        return False


def delete_flight(flights,code):
    '''
    This function deletes a flight
    '''

    for flight in flights:
        if flight['code'] == code:
            flights.remove(flight)
            return True
    return False


def get_flights_departure(flights,departure):
    '''
    This function show all flights with a given departure city
    '''
    result=[]
    for flight in flights:
        if flight['departure_city'] == departure:
            result.append(flight)

    return result


def increase_duration(flights,departure,min):
    '''
    This function increases the duration of a flight that took of from a given departure city
    '''

    if min < 10 or min > 60:
        return False

    changed= False
    for flight in flights:
        if flight['departure_city'] == departure:
            flight['duration'] += min
            changed = True
    return changed

def initial_flights():
    return[
        create_flight("083002", 45, "Cluj-Napoca", "London"),
        create_flight("OD1214",25,"Timisoara","Frankfurt"),
        create_flight("Oe1214", 27, "Timisoara", "Sofia"),
        create_flight("OX1214", 50, "Cluj-Napoca", "New York"),
        create_flight("OF1214", 40, "Cluj-Napoca", "Berlin")

    ]




