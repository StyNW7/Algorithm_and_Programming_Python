import random

# Read data from orders.txt
orders = []

try:
    with open("orders.txt", "r") as file:
        for line in file:
            line = line.strip()

            if line != "":
                data = line.split("#")

                order = {
                    "id": data[0],
                    "name": data[1],
                    "quantity": int(data[2])
                }

                orders.append(order)

except FileNotFoundError:
    with open("orders.txt", "w") as file:
        pass


while True:
    print("\nCKAFE - CAFE ORDER MANAGEMENT")
    print("==============================")
    print("1. Insert Order")
    print("2. Display Orders")
    print("3. Update Order")
    print("4. Delete Order")
    print("5. Exit")
    print("==============================")

    choice = input("Select menu [1-5]: ")

    # INSERT ORDER
    if choice == "1":
        print("\n=== INSERT ORDER ===")

        while True:
            name = input("Customer Name [5-25 characters]: ")

            if 5 <= len(name) <= 25 and name.replace(" ", "").isalpha():
                break

            print("Invalid customer name!")

        while True:
            qty = input("Quantity [1-50]: ")

            if qty.isdigit() and 1 <= int(qty) <= 50:
                break

            print("Invalid quantity!")

        # Generate unique ID
        while True:
            order_id = "DB" + str(random.randint(1000, 9999))

            found = False

            for order in orders:
                if order["id"] == order_id:
                    found = True
                    break

            if found == False:
                break

        # Create dictionary
        order = {
            "id": order_id,
            "name": name,
            "quantity": int(qty)
        }

        orders.append(order)

        # Save data to file
        with open("orders.txt", "a") as file:
            file.write(order_id + "#" + name + "#" + qty + "\n")

        print("\nOrder added successfully!")
        print("Order ID      :", order_id)
        print("Customer Name :", name)
        print("Quantity      :", qty)

        input("Press Enter to return...")


    # DISPLAY ORDERS
    elif choice == "2":
        print("\n=== DISPLAY ORDERS ===")

        if len(orders) == 0:
            print("No orders available.")

        else:
            print("No | Order ID | Customer Name | Quantity")
            print("-" * 45)

            for i in range(len(orders)):
                order = orders[i]

                print(
                    i + 1,
                    order["id"],
                    order["name"],
                    order["quantity"],
                    sep=" | "
                )

        input("Press Enter to return...")


    # UPDATE ORDER
    elif choice == "3":
        print("\n=== UPDATE ORDER ===")

        if len(orders) == 0:
            print("No orders available.")

        else:
            for i in range(len(orders)):
                order = orders[i]

                print(
                    i + 1,
                    order["id"],
                    order["name"],
                    order["quantity"],
                    sep=" | "
                )

            while True:
                row = input("Choose row number: ")

                if row.isdigit() and 1 <= int(row) <= len(orders):
                    break

                print("Invalid row number!")

            index = int(row) - 1
            order = orders[index]

            while True:
                name = input("New Customer Name: ")

                if 5 <= len(name) <= 25 and name.replace(" ", "").isalpha():
                    break

                print("Invalid customer name!")

            while True:
                qty = input("New Quantity [1-50]: ")

                if qty.isdigit() and 1 <= int(qty) <= 50:
                    break

                print("Invalid quantity!")

            # Update dictionary
            order["name"] = name
            order["quantity"] = int(qty)

            # Save updated data
            with open("orders.txt", "w") as file:
                for order in orders:
                    file.write(
                        order["id"] + "#" +
                        order["name"] + "#" +
                        str(order["quantity"]) + "\n"
                    )

            print("Order updated successfully!")

        input("Press Enter to return...")


    # DELETE ORDER
    elif choice == "4":
        print("\n=== DELETE ORDER ===")

        if len(orders) == 0:
            print("No orders available.")

        else:
            for order in orders:
                print(
                    order["id"],
                    order["name"],
                    order["quantity"],
                    sep=" | "
                )

            order_id = input("Enter Order ID to delete: ")

            index = -1

            for i in range(len(orders)):
                if orders[i]["id"] == order_id:
                    index = i
                    break

            if index == -1:
                print("Order not found.")

            else:
                confirm = input("Confirm delete [Y/N]: ")

                if confirm == "Y":
                    orders.pop(index)

                    # Save remaining data
                    with open("orders.txt", "w") as file:
                        for order in orders:
                            file.write(
                                order["id"] + "#" +
                                order["name"] + "#" +
                                str(order["quantity"]) + "\n"
                            )

                    print("Order deleted successfully!")

                else:
                    print("Delete cancelled.")

        input("Press Enter to return...")


    # EXIT
    elif choice == "5":
        print("Thank you for using CKAFE!")
        break

    else:
        print("Menu must be between 1 and 5!")