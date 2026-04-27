# Monthly Budget Calculator This program helps a user calculate their monthly budget.



# This function asks the user for a number.
def get_positive_number(prompt):
    while True:

        # The try block is used because the user may type something that is not a number.
        try:
            number = float(input(prompt))

            if number < 0:
                print("Please enter a positive number.")

            else:
                return number

        # This runs if the user types letters or symbols instead of a number.
        except ValueError:
            print("Please enter a valid number.")


# This function receives all expense values and adds them together.
def calculate_total_expenses(rent, food, transportation, phone, other_expenses):

    total_expenses = rent + food + transportation + phone + other_expenses

    return total_expenses


# This function displays the final budget results to the user.
def show_budget_result(income, total_expenses, remaining_money):

    
    print("\n----- Monthly Budget Result -----")
    print("Monthly Income: $", format(income, ".2f"))
    print("Total Expenses: $", format(total_expenses, ".2f"))
    print("Remaining Money: $", format(remaining_money, ".2f"))

    # This checks if the user has more than 500 dollars left.
    if remaining_money > 500:
        print("You are doing well with your budget.")

    # This checks if the user still has money left, but not a lot.
    elif remaining_money >= 0:
        print("You are within your budget, but you should be careful.")

    # This runs if the expenses are more than the income.
    else:
        print("You are over budget.")


# This function runs one full budget calculation.
def calculate_budget():

    income = get_positive_number("Enter your monthly income: ")

    rent = get_positive_number("Enter your rent expense: ")
    food = get_positive_number("Enter your food expense: ")
    transportation = get_positive_number("Enter your transportation expense: ")
    phone = get_positive_number("Enter your phone bill: ")
    other_expenses = get_positive_number("Enter your other expenses: ")

    # The program calls the function that adds all the expenses together.
    total_expenses = calculate_total_expenses(
        rent,
        food,
        transportation,
        phone,
        other_expenses
    )

    
    remaining_money = income - total_expenses

    
    show_budget_result(income, total_expenses, remaining_money)


# This is the main function of the program.
def main():

    
    print("Welcome to the Monthly Budget Calculator")
    print("This program will help you calculate your monthly budget.\n")

    
    repeat_program = "yes"

    while repeat_program == "yes":

        # This calls the function that runs the budget calculator.
        calculate_budget()

        repeat_program = input("\nDo you want to calculate another budget? Enter yes or no: ")

        repeat_program = repeat_program.lower()

        if repeat_program != "yes":
            print("Thank you for using the Monthly Budget Calculator.")


# This line starts the program by calling the main function.
main()