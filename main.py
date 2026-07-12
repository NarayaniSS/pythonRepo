from helper import validate_and_execute,user_input_message

user_inp = input(user_input_message)

while user_inp.lower() != "exit":
    user_input_list = user_inp.split(",")
    user_input_dict = {"days": user_input_list[0], "unit_type": user_input_list[1]}
    days=user_input_dict["days"]
    unit_type = user_input_dict["unit_type"]
    validate_and_execute(days,unit_type)
    user_inp = input(user_input_message)



