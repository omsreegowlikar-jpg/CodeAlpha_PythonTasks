stocks = {"AAPL": 180, "TSLA": 250, "GOOG": 150}

total = 0

print("Stock Portfolio Tracker")

quantities = [2, 1, 3]

i = 0
for stock in stocks:
    print("Stock:", stock, "Price:", stocks[stock], "Qty:", quantities[i])
    total += quantities[i] * stocks[stock]
    i += 1

print("Total Investment Value:", total)

with open("portfolio.txt", "w") as f:
    f.write("Total Investment: " + str(total))