stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 310
}

total_value = 0

print("Stock Portfolio Tracker")

n = int(input("Enter number of stocks you want to buy: "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if name in stocks:
        value = stocks[name] * quantity
        total_value += value
        print("Value of", name, "=", value)
    else:
        print("Stock not available")

print("\nTotal Investment Value:", total_value)

file = open("portfolio.txt", "w")
file.write("Total Investment Value: " + str(total_value))
file.close()