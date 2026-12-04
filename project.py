history = {}

while True:
    print()
    print("1. Add status")
    print("2. Show latest status")
    print("3. Show history")
    print("4. Exit")
    choice = input("Enter choice: ")

    if choice == "4":
        break

    order = input("Order name: ")

    if choice == "1":
        status = input("New status: ")
        history.setdefault(order, []).append(status)
        print("Saved")
    elif order not in history:
        print("Order not found")
    elif choice == "2":
        print("Latest status:", history[order][-1])
    elif choice == "3":
        print("History:", history[order])
    else:
        print("Wrong choice")
