# Check odd or even

def odd_even():
    number = int(input("Input a number: "))
    if number % 2 == 0:
        print("Even")
    else:
        print("Odd")

def rollercoaster():
    height = int(input("Input a height: "))
    if height >= 120:
        print("you can ride the rollercoaster")
        age = int(input("Input you age: "))
        if age <= 12:
            payment = 5
        elif age <= 18:
            payment = 7
        elif age >= 45 and age <= 55:
            payment = 0
        else:
            payment = 12
        print(f"Pay ${payment}")
    else:
        print("Not tall enough")

def pizza_delivery():
    size = input("What size pizza, S M L: ")
    pepperoni = input("Do you want pepperoni? Y/N: ")
    extra_cheese = input("Do you want extra cheese? Y/N: ")
    bill = 0

    if size == "S":
        bill += 15
        if pepperoni == "Y":
            bill += 2
    elif size == "M":
        bill += 20
        if pepperoni == "Y":
            bill += 3
    elif size == "L":
        bill += 25
        if pepperoni == "Y":
            bill += 3
    if extra_cheese == "Y":
        bill += 1
    print(f"Your bill will be ${bill}")

def choose_adventure():
    print("Welcome to the adventure!")
    first_direction = input("Would you like to go left or right? ")
    if first_direction == "right" or first_direction == "Right":
        print("You died")
        return
    swim_or_wait = input("Would you like to swim or wait?")
    if swim_or_wait == "swim" or swim_or_wait == "Swim":
        print("You died")
        return
    which_door = input("Which door to take? Red, Blue or Yellow: ")
    if which_door == "Yellow":
        print("You win")
    else:
        print("You died")



if __name__ == "__main__":
    choose_adventure()
