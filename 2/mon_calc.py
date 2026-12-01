mon = int(input("Enter the no. of the month: "))

match mon:
    case 1:
        name_mon = "Januaury"
    case 2:
        name_mon = "February"
    case 3:
        name_mon = "March"
    case 4:
        name_mon = "April"
    case 5:
        name_mon = "May"
    case 6:
        name_mon = "June"
    case 7:
        name_mon = "July"
    case 8:
        name_mon = "August"
    case 9:
        name_mon = "September"
    case 10:
        name_mon = "October"
    case 11:
        name_mon = "November"
    case 12:
        name_mon = "December"
    case _:
        name_mon = "Invalid month"

print("Your month is: ",name_mon)
