import random

option = [
    "rock",
    "paper",
    "scissor",
]



while True:
    choice = input("Write your choice(Rock, Paper, Scissor)(q to quit): ").lower()
    if choice == "q":
        break
    if choice not in option:
        print("Invalid choice")
        continue

    random_option = random.choice(option)
    print(f"Random choice is:{random_option}")

    if choice == random_option:
        print("Draw, Try again")
    elif choice == "rock":
        if random_option == "paper":
            print("Paper covers rock! You lost!")
    elif choice == "scissor":
        if random_option == "paper":
            print("Scissor covers paper! You win!")
    elif choice == "paper":
        if random_option == "rock":
            print("Paper covers paper! You win!")
    elif choice == "scissor":
        if random_option == "rock":
            print("Rock wins scissor! You lost!")
    elif choice == "rock":
        if random_option == "scissor":
            print("Rock wins scissor! You win!")

print("Thank you for playing!")