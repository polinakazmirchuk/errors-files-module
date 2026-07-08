import csv
import json

# Ваш код для завдань нижче:
with open("files/transactions.csv", "r", encoding="UTF-8") as file:
    transactions = list(csv.DictReader(file)) #створюємо список зі словників, де словник це стовпчик значення і тд
# print(transactions)
filtered_transactions = [x for x in transactions if x["status"] == "failed"]
print(filtered_transactions)

with open("files/transactions_failed.csv", "w", encoding="UTF-8", newline ="") as file:
    columns = list(filtered_transactions[0].keys())
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(filtered_transactions)

print(columns)