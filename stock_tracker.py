
# CodeAlpha Internship - Task 2
# Stock Portfolio Tracker

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

# Store user investments
portfolio = {}

print("====================================")
print("       STOCK PORTFOLIO TRACKER")
print("====================================")

print("\nAvailable Stocks and Prices:")

for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

# Get number of stocks
num_stocks = int(input("\nHow many different stocks do you want to buy? "))

# Get stock details
for i in range(num_stocks):

    stock_name = input("\nEnter stock symbol: ").upper()

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
            print("Stock added successfully!")

        else:
            print("Quantity must be greater than zero.")

    else:
        print("Stock not available!")

# Calculate total investment
total_investment = 0

print("\n====================================")
print("          YOUR PORTFOLIO")
print("====================================")

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = price * quantity

    total_investment += investment

    print("\nStock:", stock)
    print("Price: $", price)
    print("Quantity:", quantity)
    print("Investment: $", investment)

print("\n====================================")
print("Total Investment: $", total_investment)
print("====================================")

# Save portfolio to a text file
with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("======================\n")

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        investment = price * quantity

        file.write(f"\nStock: {stock}\n")
        file.write(f"Price: ${price}\n")
        file.write(f"Quantity: {quantity}\n")
        file.write(f"Investment: ${investment}\n")

    file.write(f"\nTotal Investment: ${total_investment}\n")

print("\nPortfolio saved successfully in portfolio.txt")
print("Thank you for using Stock Portfolio Tracker!")
