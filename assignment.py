def read_amount(text):
    text = text.strip()

    if not text.isdigit():
        raise ValueError("amount must be a whole number")

    amount = int(text)

    if amount < 1 or amount > 5:
        raise ValueError("amount must be from 1 to 5")

    return amount


def sell(stock, item, amount):
    if amount > stock[item]:
        raise ValueError(f"only {stock[item]} left")

    stock[item] = stock[item] - amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'item: amount'")

    parts = line.split(":")
    item = parts[0].strip().lower()
    amount = read_amount(parts[1])

    sell(stock, item, amount)

    sale_record = (item, amount)
    return sale_record


stock = {"charger": 4, "cable": 3, "case": 5, "headphones": 2}

sold = {}
accepted = 0
rejected = 0


while True:
    line = input("Enter a sale: ")

    if line.strip().lower() == "done":
        break

    try:
        sale_record = handle_line(stock, line)
        item, amount = sale_record

        sold[item] = sold.get(item, 0) + amount
        accepted += 1

        print(f"{line} -> sold")

    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")

    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown item {error}")


print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if len(sold) == 0:
    print("Sold: none")

else:
    print("Sold:")

    for item, amount in sold.items():
        print(f"  {item}: {amount}")

    best_seller = max(sold, key=sold.get)

    print(f"Best seller: {best_seller} ({sold[best_seller]} pieces)")


out_of_stock = []

for item, amount in stock.items():
    if amount == 0:
        out_of_stock.append(item)

if len(out_of_stock) == 0:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(out_of_stock)}")