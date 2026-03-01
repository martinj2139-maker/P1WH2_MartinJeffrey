# Jeffrey Martin
# 03/01/2026
# P1HW2 - Python Programming
# This program will be basic math operations and print the results to the user.

print("Hello",end=' ')
print("How are you?")
print("User to enter their budget and expenses.")
budget = float(input("Please enter your budget: "))
expenses = float(input("Please enter your expenses: "))
balance = budget - expenses
print("Your balance is: ", balance)
print(10, 20, 30, sep=', ')

print("User to enter travel destination")
destination = input("Please enter your travel destination: ")
print("You are traveling to", destination)
print(10, 20, 30, sep=', ')

print("User for amount they will spend on gas.")
gas = float(input("Please enter the amount you will spend on gas: "))
print(10, 20, 30, sep=', ')

print("User for amount they will spend on accommodation.")
accommodation = float(input("Please enter the amount you will spend on accommodation: "))
print(10, 20, 30, sep=', ')

print("User for amount they will spend on food.")
food = float(input("Please enter the amount you will spend on food: "))
print(10, 20, 30, sep=', ')

total_expenses = gas + accommodation + food
print("Total expenses:", total_expenses)

print("User add expenses to budget.")
budget = budget - total_expenses
print("Your updated budget is:", budget)

print("User subtract expenses from balance.")
balance = balance - total_expenses
print("Your updated balance is:", balance)
print("User Display final results.")
print("Final results:")
print("Destination:", destination)
print("Total expenses:", total_expenses)
print("Updated budget:", budget)
print("Updated balance:", balance) 

# This program calculates and displays travel expenses

# Enter Budget: 1200

# Enter your travel destination: Nashville

# How much do you think will spend on gas? 250

# Approximately, how much will you need for accommodation/hotel? 600
    
# Last, how much do you need for food? 300
    
#-------Travel Expenses-------
Location: Nashville
# Initial Budget: 1200

Fuel: 250
Accommodation: 600
Food: 300

# Remaining Balance: 50
