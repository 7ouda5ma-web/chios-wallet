import random

print("Welcome to the whose wallet")

print("You will give a list of names, and I will pick a person to pay")

names_string = input("Enter names separated by commas: ").split(",")

print(f"Please ask '{random.choice(names_string)}' to take his wallet out. Dinner is on him.")
