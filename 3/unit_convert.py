def convert_units(value, unit):
    unit = unit.lower()
    if unit in ("km", "kilometer", "kilometers"):
        kilometers = value
    elif unit in ("mile", "miles"):
        kilometers = value / 0.621371
    elif unit in ("m", "meter", "meters"):
        kilometers = value / 1000
    else:
        raise ValueError("Unit must be kilometers, miles, or meters")

    miles = kilometers * 0.621371
    meters = kilometers * 1000
    return miles, meters


distance = float(input("Enter the distance in kilometers: "))
miles, meters = convert_units(distance, "km")

print("Distance in miles:", miles)
print("Distance in meters:", meters)
