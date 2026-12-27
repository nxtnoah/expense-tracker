import json

def add_expense(expenses):
    amount = float(input("Enter Amount: "))
    category = input("Enter Category: ")
    date = input("Enter Date (YYYY-MM-DD): ")
    expenses.append({"Amount":amount,"Category":category,"Date":date})

def list_expense(expenses):
        if not expenses:
            print("No Expense Added yet.")
        for listnum, expense in enumerate(expenses, start=1):
            print(f"{listnum}. {expense['Amount']} | {expense['Category']} | {expense['Date']}")

# Storing Expenses as JSON.
def save(expenses):
    with open("expenses.json", "w") as file:
        json.dump(expenses, file)

def load():
    try:
        with open("expenses.json") as file:
            copy = json.load(file)
        return copy
    except FileNotFoundError:
        return []

expenses = load()

while True:
    print("Add\nList\nDelete\nTotals\nQuit")
    userinput = input("Enter your choice: ")
    userinput = userinput.lower()
    userinput = userinput.strip()
    if userinput == "add":
        add_expense(expenses)
        save(expenses)
    elif userinput == "list":
        list_expense(expenses)
    elif userinput == "delete":
        print("User has chosen to Delete.\n")
    elif userinput == "totals":
        print("User has chosen Totals.\n")
    elif userinput == "quit":
        break
    else:
        print("Invalid Input.\n")