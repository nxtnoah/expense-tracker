expenses = []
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
while True:
    print("Add\nList\nDelete\nTotals\nQuit")
    userinput = input("Enter your choice: ")
    userinput = userinput.lower()
    userinput = userinput.strip()
    if userinput == "add":
        add_expense(expenses)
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