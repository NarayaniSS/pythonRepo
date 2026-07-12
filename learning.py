# # This is a sample Python script.
#
# # Press Shift+F10 to execute it or replace it with your code.
# # Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
#
#
# def print_hi(name):
#     # Use a breakpoint in the code line below to debug your script.
#     print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.
#
#
# # Press the green button in the gutter to run the script.
# if __name__ == '__main__':
#     print_hi('PyCharm')
#
# # See PyCharm help at https://www.jetbrains.com/help/pycharm/

import os
import math
import datetime
import logging

# STRING CONCATENATION , STRING FORMATTING
print(f"Hello number {50}")
number = 5*8+10
print(f"the number is {number}")
print("The number is "+ str(number))

#VARIABLES AND FUNCTIONS

seconds = 24 * 60 * 60
hours = 24
minutes = 24 * 60

def calculate_seconds(days):
    print(f"{days} day(s) have {days * seconds} seconds, {days * hours} hours and {days * minutes} minutes")
    #return f"{days} day(s) have {days * minutes} minutes!"


#USER INPUT

# number_of_days = int(input("Hey user, enter number of days\n"))
# result_minutes = calculate_seconds(number_of_days)
# print(result_minutes)

#BOOLEAN AND IF CONDITIONS



def validate_and_execute(num1):
    if num1.isdigit():
        num = int(num1)
        if num > 0:
                calculate_seconds(num)
        elif num == 0:
            print(f"{num} is equal to 0!")
        # else:
        #     print(f"{num} is negative!, cannot do the conversion")
    else:
        print(f"{num1} is not a positive number or a number!")


# print(type(1))
# print(type("words"))
# print(type(-1))
# print(type(True) )
# print(type(False))

#ERROR HANDLING

try:
    input_number = int(input("Enter a number to get square: \n"))
    print(f"Given number {input_number} is valid! and its square is {input_number**2}")
except ValueError:
    print(f"Given number is not valid!")
except ZeroDivisionError:
    print(f"Given number is not valid!")
except Exception as ex:
    print(ex)

#WHILE LOOP

user_inp = input("Enter a number to convert: \n")
while user_inp.lower() != "exit":
    validate_and_execute(user_inp)
    user_inp = input("Enter a number to convert: \n")

#LIST AND FOR LOOP

user_input = input("Enter comma separated list of values to convert: \n")
# to get the list

user_input1 = user_input.split(",")
# split defaults by whitespace
# print(type(user_input1))
# returns class list

set_of_values = set(user_input1)
#remove duplicates

for item in set_of_values:
    validate_and_execute(item)

# Modules keep related python code together, used for referencing one or more functions/variables from one file to another
#Built-in modules such as Math, datetime, os

print(os.name)
print(math.pi)
print(datetime.datetime.today())

logger = logging.getLogger("LEARNING")
logger.error("some error in the app")
logger.setLevel(logging.DEBUG)
