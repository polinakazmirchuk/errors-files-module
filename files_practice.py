import csv
import json

# Ваш код для завдань нижче:
# with open("files/transactions.csv", "r", encoding="UTF-8") as file:
#     transactions = list(csv.DictReader(file)) #створюємо список зі словників, де словник це стовпчик значення і тд
# # print(transactions)
# filtered_transactions = [x for x in transactions if x["status"] == "failed"]
# print(filtered_transactions)
#
# with open("files/transactions_failed.csv", "w", encoding="UTF-8", newline ="") as file:
#     columns = list(filtered_transactions[0].keys())
#     writer = csv.DictWriter(file, fieldnames=columns)
#     writer.writeheader()
#     writer.writerows(filtered_transactions)
#
# print(columns)
#
# s = 0
# with open("files/users.json", "r", encoding="UTF-8") as file:
#     data = json.load(file)
#     for elem in data:
#         if elem[""]


with open("files/clients.csv", "r", encoding="UTF-8") as file:
    data_transactions = list(csv.DictReader(file))

for client in data_transactions:
    client["total_spent"] = 0


with open("files/history.json", "r", encoding="UTF-8") as file:
    data = json.load(file)

for elem in data:
    elem[""]