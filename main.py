from helpers import *

drivers = []
points = []
choice = 0
print("----------------------\nMOTOR RACING SEASON CALCULATOR \n----------------------\n")
number = input("Please enter the number of races in the Season ")

while not number.isdigit():
    print("That was not the number of races.")
    number = input("Please enter the number of races in the Season ")

races = int(number)


while choice != 3:
    print("\nPlease choose one of the following.\n 1) Add Driver and Results.\n 2) Show Championship Results.\n 3) QUIT")
    choice = input("\nPlease enter a number: ")
    if choice =='1':
        add_driver(drivers, points, races)
    elif choice =='2':
        show_championship(drivers, points)
    elif choice == '3':
        break
    else:
        print("That was not a valid answer.")