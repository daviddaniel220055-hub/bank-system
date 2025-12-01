import re

class Account:
    def __init__(self, name, age, phone, balance=0):
        self.name = name
        self.age = age
        self.phone = phone
        self.balance = balance

    def validate_phone(self):
        pattern = r"^(080|081|090|091|070)\d{8}$"
        return re.match(pattern, self.phone)

    def validate_age(self):
        if self.age < 18:
            return f"You can't have an account, you are a minor, {self.name}."
        else:
            return f"Account created successfully for {self.name}"

    def deposit(self, amount):
        amount = float(amount)
        self.balance += amount
        return f"Deposited {amount}. New balance: {self.balance}"

    def withdraw(self, amount):
        amount = float(amount)
        if amount > self.balance:
            return "Insufficient balance."
        self.balance -= amount
        return f"Withdrawn {amount}. New balance: {self.balance}"


try:
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    phone = input("Enter your phone number: ")

    info = Account(name, age, phone)

    if not info.validate_phone():
        print("Please enter a real phone number.")
    else:
        print(info.validate_age())

    choice = input("Do you want to deposit or withdraw? ").lower()

    if choice == "deposit":
        amount = input("Enter deposit amount: ")
        print(info.deposit(amount))

    elif choice == "withdraw":
        amount = input("Enter withdrawal amount: ")
        print(info.withdraw(amount))

    else:
        print("Invalid option.")

except Exception as e:
    print(f"An error occurred: {e}")