def restaurant_meal():
    """
    Write a program that calculates the total amount of a meal purchased at a restaurant.
    The program should ask the user to enter the charge for the food and then calculate the amounts with an 18 percent tip and 7 percent sales tax.
    Display each of these amounts and the total price.
    """
    # Define constants for tip rate and sales tax
    TIP_RATE = 0.18
    SALES_TAX_RATE = 0.07

    # Define the restaurant menu as a dictionary
    menu = {
        "cheeseburger": 8.99,
        "fries": 3.49,
        "sundae": 4.99,
        "soda": 1.99,
    }

    # Display the menu to the user
    print("-------- Our Menu --------")
    for item, price in menu.items():
        print(f"{item.capitalize()}: ${price:.2f}")
    print("--------------------------")

    # Initialize the total food charge
    food_charge = 0.0

    print("Enter the price of each item. Type '0' when you are finished.")
    print("--------------------------\n")

    # Start a loop to collect multiple item prices
    while True:
        user_input = input("Enter item price:")

        # Check for the exit condition
        if user_input.lower() == "0":
            break

        try:
            # Convert input to a float and add to the total
            item_price = float(user_input)
            if item_price > 0:
                food_charge += item_price
            else:
                print("Price must be a positive number. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number or '0' if you are finished.")

    # Check if any food was ordered before proceeding
    if food_charge > 0:
        # Calculate the tip amount
        tip_amt = food_charge * TIP_RATE

        # Calculate the sales tax amount
        sales_tax_amt = food_charge * SALES_TAX_RATE

        # Calculate the total cost
        total_price = food_charge + tip_amt + sales_tax_amt

        # Display the Total, along with the tip and sales tax
        print("\n--- Your Bill ---")
        print(f"Subtotal:    ${food_charge:.2f}")
        print(f"Tip (18%):   ${tip_amt:.2f}")
        print(f"Sales tax (7%): ${sales_tax_amt:.2f}")
        print("-----------------")
        print(f"Total:       ${total_price:.2f}")
    else:
        print("No items were added to the bill. Thank you!")


# Run the program
restaurant_meal()
