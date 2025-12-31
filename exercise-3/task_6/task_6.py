def dd_to_dms(dd, is_latitude=True):

    #החלק השלם
    degrees = int(abs(dd))
    #החלק העשרוני
    fraction = abs(dd) - degrees
    
    minutes = int(fraction * 60)
    seconds = (fraction * 60 - minutes) * 60

    #כיוון
    if is_latitude:
        #רוחב
        direction = "N" if dd >= 0 else "S"
    else:
        #אורך
        direction = "E" if dd >= 0 else "W"

    return [degrees, minutes, round(seconds, 2), direction]

# דוגמה לשימוש:
coordinates = {
    "anchorage": {"dd": [-149.9002, 41.2181]},
    "los_angeles": {"dd": [-118.2437, 34.0522]}
}


for city, data in coordinates.items():
    longitude_dd, latitude_dd = data["dd"]
    data["dms"] = [
        #שליחה לפונקציה אורך\רוחב
        dd_to_dms(longitude_dd, is_latitude=False),
        dd_to_dms(latitude_dd, is_latitude=True)
    ]

print(coordinates)
