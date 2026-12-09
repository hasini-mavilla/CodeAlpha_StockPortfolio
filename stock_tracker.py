
# Stock Portfolio Tracker

# Step 1: Define stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 400
}

# Step 2: Store user investments
portfolio = {}

# Step 3: Display welcome message
print("===================================")
print("       STOCK PORTFOLIO TRACKER")
print("===================================")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

# Step 4: Get stock details from user
while True:

    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper().strip()

    # Stop taking input
    if stock_name == "DONE":
        break

    # Step 5: Check stock availability
    if stock_name not in stock_prices:
        print("Stock not available!")
        continue

    # Step 6: Get quantity
    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

    except ValueError:
        print("Please enter a valid whole number!")
        continue

    # Step 7: Store stock quantity
    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    print("Stock added successfully!")

# Step 8: Calculate total investment
total_investment = 0

print("\n========== YOUR PORTFOLIO ==========")

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = price * quantity

    total_investment += investment

    print(stock, "| Quantity:", quantity,
          "| Price: $", price,
          "| Total: $", investment)

# Step 9: Display total
print("\nTotal Investment: $", total_investment)

# Step 10: Save result to text file
with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("======================\n")

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        investment = price * quantity

        file.write(
            f"{stock} | Quantity: {quantity} | "
            f"Price: ${price} | Total: ${investment}\n"
        )

    file.write(f"\nTotal Investment: ${total_investment}")

print("\nPortfolio saved successfully in portfolio.txt")
