
# Appointment Scheduling Software

import os
os.system("cls")
from datetime import datetime

List_of_Appointments = []
Customer_Information = []


def show_menu():
    print("\n=== Appointment Scheduling Software ===")
    choice = input(
        "Choose an option:\n"
        "1. Add customer\n"
        "2. Add appointment\n"
        "3. Show customers\n"
        "4. Show appointments\n"
        "5. Exit\n"
        "6. Remove appointment\n"
        "7. Edit appointment\n"
        "8. Search appointment\n"
    )

    print("\033[93m_______________________________________\033[0m\n")
    return choice


def Customers():
    Name = input("Enter the customer's name:\n")
    phoneNumber = input("Enter the customer's number:\n")

    print("\033[93m_______________________________________\033[0m\n")

    while not phoneNumber.isdigit() or not phoneNumber.startswith(("090", "091")) or len(phoneNumber) != 11:
        print("Number must start with 090 or 091 and must be eleven digits long.")
        phoneNumber = input("Enter the customer's number:\n")

    return {
        "name": Name,
        "phone": phoneNumber,
    }


def Customers_Turn(name):

    while True:
        Appointment_Date = input(
            "Enter the customer's appointment date (YYYY-MM-DD):\n"
        )

        try:
            datetime.strptime(Appointment_Date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date. Example: 2026-12-25")

    while True:
        Appointment_Time = input(
            "Enter the customer's appointment time (HH:MM):\n"
        )

        try:
            datetime.strptime(Appointment_Time, "%H:%M")
            break
        except ValueError:
            print("Invalid time. Example: 14:30")

    return {
        "customer's name": name,
        "Appointment Date ": Appointment_Date,
        "Appointment_Time": Appointment_Time,
    }


def remove_appointment():
    name = input("Enter the customer's name to remove their appointment:\n")

    for appointment in List_of_Appointments:
        if appointment["customer's name"] == name:
            List_of_Appointments.remove(appointment)
            print(f"Appointment for {name} has been removed.")
            return

    print(f"No appointment found for {name}.")


def Search_appointment():
    customer_name = input(
        "Enter the customer's name to search for their appointment:\n"
    )

    for appointment in List_of_Appointments:
        if appointment["customer's name"] == customer_name:
            print(f"Appointment found for {customer_name}:")
            print(f"Date: {appointment['Appointment Date ']}")
            print(f"Time: {appointment['Appointment_Time']}")
            return

    print(f"No appointment found for {customer_name}.")


def Edit_appointment():
    name = input("Enter the customer's name to edit their appointment:\n")

    for appointment in List_of_Appointments:
        if appointment["customer's name"] == name:

            while True:
                new_date = input("Enter the new appointment date (YYYY-MM-DD):\n")

                try:
                    datetime.strptime(new_date, "%Y-%m-%d")
                    break
                except ValueError:
                    print("Invalid date.")

            while True:
                new_time = input("Enter the new appointment time (HH:MM):\n")

                try:
                    datetime.strptime(new_time, "%H:%M")
                    break
                except ValueError:
                    print("Invalid time.")

            appointment["Appointment Date "] = new_date
            appointment["Appointment_Time"] = new_time

            print(f"Appointment for {name} has been updated.")
            return

    print(f"No appointment found for {name}.")


while True:

    choice = show_menu()

    match choice:

        case "1":
            customer = Customers()
            Customer_Information.append(customer)
            print("Customer added successfully.")

        case "2":
            name = input("Enter the customer's name:\n")

            customer_found = False

            for customer in Customer_Information:
                if customer["name"] == name:

                    customers_Turn = Customers_Turn(customer["name"])
                    List_of_Appointments.append(customers_Turn)

                    print("Appointment added successfully.")
                    customer_found = True
                    break

            if not customer_found:
                print("Customer not found. Please add the customer first.")

        case "3":
            print("Customer Information:")

            for customer in Customer_Information:
                print(
                    f"Name: {customer['name']}, "
                    f"Phone: {customer['phone']}"
                )

        case "4":
            print("Appointments:")

            for appointment in List_of_Appointments:
                print(
                    f"Customer: {appointment["customer's name"]}, "
                    f"Date: {appointment['Appointment Date ']}, "
                    f"Time: {appointment['Appointment_Time']}"
                )

        case "5":
            print("Goodbye!")
            break

        case "6":
             remove_appointment()

        case "7":
             Edit_appointment() 

        case "8":
             Search_appointment()       

        case _:
            print("Invalid choice, try again.")
