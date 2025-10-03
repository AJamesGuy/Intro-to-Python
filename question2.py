print(f"1. Pizza - $15.99\n2. Burger - $12.50\n3. Salad - $9.99\n4. Pasta - $13.75")

try:
    choice = int(input("Select a menu item (1-4): "))
    if choice == 1:
        price = 15.99
        food = "Pizza - $15.99"
    elif choice == 2:
        price = 12.50
        food = "Burger - $12.50"
    elif choice == 3:
        price = 9.99
        food = "Salad - $9.99"
    elif choice == 4:
        price = 13.75
        food = "Pasta - $13.75"
    else:
        print("Please select a menu option (1-4)")
except TypeError:
    print("Please enter a number (1-4)")

try:
    drink = input("Would you like a drink? (+$2.50) (yes/no): ")

    if drink.lower() == "yes":
        price += 2.50
        drink = "Yes - $2.50"
    elif drink.lower() == "no":
        drink = "No"
    else:
        print("Please select an option (yes/no)")
except TypeError:
    print('Please enter an option (yes/no)')

print(f"\n== YOUR ORDER ==\nFood: {food}\nDrink: {drink}")
print(f"Subtotal: ${price:.2f}")
print(f"Tax (8%): ${price * 0.08:.2f}")
print(f"Total: ${price + (price * 0.08):.2f}")


