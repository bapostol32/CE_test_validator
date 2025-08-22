# Shopping cart program

foods = []
prices = []
total = 0

while True:
    food = input("Enter a food to buy (q to quit): ").lower()
    if food == "q":
        break

    price = float(input(f"Enter the price for {food}: "))  # Prompt for the price
    foods.append(food)  # Add the food to the foods list
    prices.append(price)  # Add the price to the prices list

# Print the shopping cart summary
print("\nShopping Cart Summary:")
for i in range(len(foods)):
    print(f"{foods[i]}: ${prices[i]:.2f}")

total = sum(prices)  # Calculate the total price
print(f"Total: ${total:.2f}")