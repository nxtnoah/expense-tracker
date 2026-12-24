while True:
    print("Add\nList\nDelete\nTotals\nQuit")
    userinput = input("Enter your choice: ")
    userinput = userinput.lower();
    userinput = userinput.strip()
    if userinput == "add":
        print("User has chosen to Add.\n")
    elif userinput == "list":
        print("User has chosen List.\n")
    elif userinput == "delete":
        print("User has chosen to Delete.\n")
    elif userinput == "totals":
        print("User has chosen Totals.\n")
    elif userinput == "quit":
        break
    else:
        print("Invalid Input.\n")