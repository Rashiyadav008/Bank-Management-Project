import streamlit as st
from hello import Bank

bank = Bank()

st.set_page_config(page_title="Bank Management System")

st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Account Details",
        "Update Details",
        "Delete Account"
    ]
)

# CREATE ACCOUNT
if menu == "Create Account":

    st.header("Create Account")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=18)
    email = st.text_input("Email")
    pin = st.text_input("4-digit PIN", type="password")

    if st.button("Create Account"):

        success, result = bank.create_account(
            name,
            age,
            email,
            pin
        )

        if success:
            st.success("Account created successfully")
            st.write("Account Number:", result["account_no"])
        else:
            st.error(result)

# DEPOSIT
elif menu == "Deposit Money":

    st.header("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=0)

    if st.button("Deposit"):

        success, msg = bank.deposit(
            acc,
            pin,
            amount
        )

        if success:
            st.success(msg)
        else:
            st.error(msg)

# WITHDRAW
elif menu == "Withdraw Money":

    st.header("Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=0)

    if st.button("Withdraw"):

        success, msg = bank.withdraw(
            acc,
            pin,
            amount
        )

        if success:
            st.success(msg)
        else:
            st.error(msg)

# DETAILS
elif menu == "Account Details":

    st.header("Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show Details"):

        user = bank.find_user(acc, pin)

        if user:
            st.subheader("User Information")

            st.write("Name :", user["name"])
            st.write("Age :", user["age"])
            st.write("Email :", user["email"])
            st.write("Balance :", user["balance"])

        else:
            st.error("Invalid credentials")

# UPDATE
elif menu == "Update Details":

    st.header("Update Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("Current PIN", type="password")

    new_name = st.text_input("New Name")
    new_email = st.text_input("New Email")
    new_pin = st.text_input("New PIN", type="password")

    if st.button("Update"):

        success, msg = bank.update_details(
            acc,
            pin,
            new_name,
            new_email,
            new_pin
        )

        if success:
            st.success(msg)
        else:
            st.error(msg)

# DELETE
elif menu == "Delete Account":

    st.header("Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete Account"):

        success, msg = bank.delete_account(
            acc,
            pin
        )

        if success:
            st.success(msg)
        else:
            st.error(msg)