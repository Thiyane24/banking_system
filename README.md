Bank Account Management System
Overview

This project is a simple implementation of a BankAccount class in Python. It demonstrates core Object-Oriented Programming (OOP) concepts such as encapsulation, private attributes, property decorators (getters and setters), and input validation.

The system simulates basic banking operations including deposits and withdrawals while ensuring that the account remains in a valid state.

Objectives

The purpose of this project is to practice:

Creating and using classes

Defining private attributes

Implementing getters and setters using @property

Validating user input

Raising appropriate exceptions

Maintaining data integrity within an object

Features

Create a bank account with an account holder name and initial balance

Prevent negative initial balances

Deposit funds into the account

Withdraw funds from the account

Prevent overdrafts

Access account details safely using properties

Class Design
Class: BankAccount
Private Attributes

__account_holder

__balance

These attributes are private to prevent direct external modification.

Public Interface

account_holder (property)
Returns the account holder's name.

balance (property)
Returns the current account balance.

balance (setter)
Allows controlled modification of the balance with validation.

deposit(amount)
Adds a valid amount to the account balance.

withdraw(amount)
Deducts a valid amount if sufficient funds are available.

Business Rules

The following rules are enforced:

Account holder must be a string.

Balance must be an integer or float.

Balance cannot be negative.

Deposit amount must be greater than zero.

Withdrawal amount must be greater than zero.

Withdrawal cannot exceed the current balance.

If any rule is violated, the program raises a TypeError or ValueError.

Example Usage
account = BankAccount("Thiyane Xavier", 1950)

account.deposit(450)
account.withdraw(300)

print(account.balance)
Expected Output
2100
Concepts Demonstrated

Encapsulation

Defensive programming

Exception handling

Property decorators

State validation

Possible Improvements

Future enhancements could include:

Transaction history tracking

Automatic account number generation

Account-to-account transfers

Unit testing

Interest calculation methods

Conclusion

This project demonstrates a structured approach to designing a simple object-oriented system in Python. It reinforces best practices for protecting internal object state and validating user input, which are fundamental skills for building reliable software systems.
