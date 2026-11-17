MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0,
}


#TODO 2: Print Report
def report():
    print(f"Water: {resources["water"]}ml")
    print(f"Milk: {resources["milk"]}ml")
    print(f"Coffee: {resources["coffee"]}g")
    print(f"Money: ${resources["money"]}")


#TODO 3: Check Resources Sufficient
def check_resources(current_resources, chosen_order):
    ingredients = MENU[chosen_order]["ingredients"]

    for item, amount_needed in ingredients.items():
        if current_resources.get(item, 0) < amount_needed:
            print(f"Sorry, not enough {item}.")
            return False
    return True


# TODO 4: Chek Transaction Successful
def checking_money(inserted_money, chosen_order):
    cost = MENU[chosen_order]["cost"]
    if inserted_money >= cost:
        change = round(inserted_money - cost, 2)
        if change > 0:
            print(f"Here is ${change} in change.")
        resources["money"] += cost
        return True
    else:
        print("Sorry, that's not enough money. Money refunded.")
        return False


# TODO 5: Make Coffee
def making_coffee(chosen_order):
    ingredients = MENU[chosen_order]["ingredients"]
    for item, amount in ingredients.items():
        resources[item] -= amount
    print(f"Here is your {chosen_order} ☕. Enjoy!")


# FINAL PROCEDURE
def coffee_machine():
    is_on = True

    # Selection mapping for numerical inputs
    drink_options = {
        "1": "espresso",
        "2": "latte",
        "3": "cappuccino",
        "espresso": "espresso",
        "latte": "latte",
        "cappuccino": "cappuccino"
    }

    while is_on:
        customer_order = input("\nWhat would you like? (1.Espresso $1.5 / 2.Latte $2.5 / 3.Cappuccino $3.0): ").lower()

        if customer_order == "off":
            is_on = False
            print("Turning off the machine...")
        elif customer_order == "report":
            report()
        elif customer_order in drink_options:
            drink_name = drink_options[customer_order]

            # Check resources before asking for money
            if check_resources(resources, drink_name):
                customer_money = float(input("Please insert the money: $"))
                if checking_money(customer_money, drink_name):
                    making_coffee(drink_name)
        else:
            print("Invalid option. Please try again.")

# Run the machine
coffee_machine()