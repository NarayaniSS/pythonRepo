
def days_to_units(input_days,unit_ty):
    # if "hours" == unit_ty.lower():
    #     print(f"{input_days} day(s) have  {input_days * 24} {unit_ty}")
    # elif unit_ty.lower() == "minutes":
    #     print(f"{input_days} day(s) have  {input_days * 24 * 60} {unit_ty}")
    # elif unit_ty.lower() == "seconds":
    #     print(f"{input_days} day(s) have  {input_days * 24 * 60 * 60} {unit_ty}")
    # else:
    #     print("Invalid unit type! Unable to convert.")

    match unit_ty.lower():
        case "hours":
            print(f"{input_days} day(s) have  {input_days * 24} {unit_ty}")
        case "minutes":
            print(f"{input_days} day(s) have  {input_days * 24 * 60} {unit_ty}")
        case "seconds":
            print(f"{input_days} day(s) have  {input_days * 24 * 60 * 60} {unit_ty}")
        case _ :
            print("Invalid unit type! Unable to convert.")



def validate_and_execute(num1,unit):
    if num1.isdigit():
        num = int(num1)
        if num > 0:
                days_to_units(num,unit)
        elif num == 0:
            print(f"{num} is equal to 0! cannot convert")
        # else:
        #     print(f"{num} is negative!, cannot do the conversion")
    else:
        print(f"{num1} is neither a positive number nor a number! Unable to convert.")

user_input_message="Enter number of days and unit type to convert as comma separated values: \n"