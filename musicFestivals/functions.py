


def create_festival(name,month,ticket_cost,artists):
    '''
    This function creates a festival

    :param name:e.g. Untold
    :param month: int between 1-12
    :param ticket_cost:e.g. 500
    :param artists: a list of artists that perform
    '''

    return {
        "name":name,
        "month":month,
        "ticket_cost":ticket_cost,
        "artists":artists
    }



def validate_festival(festivals,name,month):
    '''
    This function checks if a festival is valid (month is in the interval [1,12] and there is no other festival with the same name)

    '''

    if month < 1 or month > 12:
        return "Invalid Month"

    for festival in festivals:
        if festival["name"].lower() == name.lower():
            return "Festival already exists"

    return "OK"


def add_new_festival(festivals,name,month,ticket_cost,artists):
    '''
    This function adds a new music festival
    '''
    ok=validate_festival(festivals,name,month)

    if ok == "OK":
        festivals.append(create_festival(name,month,ticket_cost,artists))
        return True
    else:
        return False


def show_festivals_season(festivals,season):
    '''
    This function shows all festivals taking place during a given season(one of winter ,spring ,summer,autumn)
    '''

    seasons = {
        "winter":[12,1,2],
        "spring":[3,4,5],
        "summer":[6,7,8],
        "autumn":[9,10,11]
    }

    season=season.lower()
    if season in seasons:
        months=seasons[season]
    else:
        months=[]

    result=[]
    for festival in festivals:
        if festival["month"] in months:
            result.append(festival)

    #result.sort(key=lambda x: (x["month"] , x["name"]))

    return result




def show_festivals_artist(festivals,artist):
    '''
    This function shows all festivals where a given artist will perform

    '''

    result = []
    for festival in festivals:
        for festival_artist in festival["artists"]:
            if festival_artist.lower() == artist.lower():
                result.append(festival)
                break

   # result.sort(key=lambda x: x["month"])
    return result

def month_name(month):
    names={
        1:"January",
        2:"February",
        3:"March",
        4:"April",
        5:"May",
        6:"June",
        7:"July",
        8:"August",
        9:"September",
        10:"October",
        11:"November",
        12:"December"
    }
    return names.get(month,"Unknown")

def initial_festivals():
    return [
        create_festival("untold",8,800,["a","b","c"]),
        create_festival("electric castle",7,500,["a","ab","abc"]),
        create_festival("nerersea",7,450,["c","d"]),
        create_festival("Rock", 5, 200, ["z", "x", "y"]),
        create_festival("beach please", 7, 1200, ["a", "i", "b"]),
        create_festival("Jazz", 10, 300, ["n", "m"]),
    ]