import json
import random
import string
from pathlib import Path


class Bank:
    database = "data.json"

    def __init__(self):
        self.data = self.load_data()

    def load_data(self):
        if Path(self.database).exists():
            with open(self.database, "r") as f:
                try:
                    return json.load(f)
                except:
                    return []
        return []

    def save_data(self):
        with open(self.database, "w") as f:
            json.dump(self.data, f, indent=4)

    def generate_account_no(self):
        while True:
            acc = ''.join(
                random.choices(
                    string.ascii_uppercase + string.digits,
                    k=8
                )
            )

            if not any(user.get("account_no") == acc for user in self.data):
                return acc

    def find_user(self, account_no, pin):
        for user in self.data:
            if user["account_no"] == account_no and user["pin"] == pin:
                return user
        return None

    def create_account(self, name, age, email, pin):

        if age < 18:
            return False, "Age must be 18+"

        if len(str(pin)) != 4:
            return False, "PIN must contain exactly 4 digits"

        user = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "account_no": self.generate_account_no(),
            "balance": 0
        }

        self.data.append(user)
        self.save_data()

        return True, user

    def deposit(self, account_no, pin, amount):

        user = self.find_user(account_no, pin)

        if not user:
            return False, "Invalid account number or PIN"

        if amount <= 0:
            return False, "Invalid amount"

        user["balance"] += amount
        self.save_data()

        return True, "Money deposited successfully"

    def withdraw(self, account_no, pin, amount):

        user = self.find_user(account_no, pin)

        if not user:
            return False, "Invalid account number or PIN"

        if amount <= 0:
            return False, "Invalid amount"

        if amount > user["balance"]:
            return False, "Insufficient balance"

        user["balance"] -= amount
        self.save_data()

        return True, "Money withdrawn successfully"

    def update_details(self, account_no, pin, name, email, new_pin):

        user = self.find_user(account_no, pin)

        if not user:
            return False, "Invalid credentials"

        if name:
            user["name"] = name

        if email:
            user["email"] = email

        if new_pin:
            if len(str(new_pin)) != 4:
                return False, "PIN should be 4 digits"

            user["pin"] = int(new_pin)

        self.save_data()

        return True, "Details updated"

    def delete_account(self, account_no, pin):

        user = self.find_user(account_no, pin)

        if not user:
            return False, "Invalid credentials"

        self.data.remove(user)
        self.save_data()

        return True, "Account deleted"