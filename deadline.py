from datetime import datetime

def calculate_deadline(deadlinedate):
    today = datetime.today()
    formatted_deadline = datetime.strptime(deadlinedate, "%d/%m/%Y")
    print(type(formatted_deadline))
    days_due = formatted_deadline - today
    return days_due.days

user_input = input("Please enter the goal and its deadline in csv: \n")
input_list = user_input.split(",")
goal = input_list[0]
deadline = input_list[1]
due = calculate_deadline(deadline)
print(f"Number of days remaining to complete your goal - {goal} : {due} days")