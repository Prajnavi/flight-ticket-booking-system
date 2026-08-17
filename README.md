---

# Flight Ticket Booking System

---

A console-based **Flight Ticket Booking System developed in Python** as part of my learning journey to understand and practice **conditional statements**.

The project simulates a basic flight ticket booking process where users can log in, select domestic or international flights, enter passenger details, choose travel class, seat, meal, baggage options, select a payment method and receive a booking confirmation with the final ticket amount.

> **Note:** This is a learning project created while practicing Python conditional statements. 

---

##  Project Overview

The **Flight Ticket Booking System** is a menu-driven Python console application.

The main purpose of developing this project was to practice how conditional statements can be used to control different decision-making scenarios in a real-world-like application.

The program contains multiple decision-making situations such as:

* Checking whether the user is logged in
* Validating login credentials
* Selecting domestic or international flights
* Checking passport and VISA requirements
* Selecting a flight
* Selecting travel class
* Selecting a seat
* Selecting a meal
* Selecting baggage options
* Calculating additional charges
* Calculating GST
* Applying discounts
* Selecting a payment method
* Confirming the booking
* Handling invalid inputs

---

##  Learning Objectives

This project was created mainly to practice the following Python concepts:

### 1. `if` statements

Used to execute code when a particular condition is true.

Example scenarios:

* Checking login status
* Checking whether a selected option is valid
* Checking passport availability

### 2. `if-else` statements

Used when there are two possible outcomes.

Example:

* Correct login vs incorrect login
* Passport available vs passport unavailable
* Payment successful vs payment failed

### 3. `if-elif-else` statements

Used when there are multiple possible conditions.

Example:

* Different responses for wrong user ID and wrong password
* Different options for domestic and international travel

### 4. Nested conditional statements

The project contains multiple levels of conditions.

For example:

```text
Flight Type
│
├── Domestic
│   └── Select Flight
│       └── Passenger Details
│           └── Class
│               └── Seat
│                   └── Meal
│                       └── Baggage
│                           └── Payment
│
└── International
    └── Passport Check
        └── VISA Check
            └── Select Flight
                └── Passenger Details
                    └── Class
                        └── Seat
                            └── Meal
                                └── Baggage
                                    └── Payment
```

This helped understand how multiple conditions can be combined to create a complete program flow.

---

##  Features

###  Login Validation

The program first checks whether the user is logged in.

For learning and testing purposes, dummy credentials are used:

```text
User ID: user123
Password: user123
```

These credentials are **only for demonstrating the login condition** and are not real authentication credentials.

---

###  Flight Type Selection

The user can choose between:

1. Domestic Flight
2. International Flight

---

### Domestic Flights

The program provides sample domestic flights such as:

| Flight | From      | To        |
| ------ | --------- | --------- |
| SK101  | Bengaluru | Delhi     |
| SK102  | Bengaluru | Mumbai    |
| SK103  | Chennai   | Hyderabad |
| SK104  | Delhi     | Mumbai    |

The user can select a flight and view its:

* Flight number
* Source
* Destination
* Departure time
* Arrival time
* Duration
* Price

---

### International Flights

The program provides sample international flights such as:

| Flight | From      | To        |
| ------ | --------- | --------- |
| SK201  | Bengaluru | Dubai     |
| SK202  | Bengaluru | Singapore |
| SK203  | Delhi     | London    |
| SK204  | Mumbai    | New York  |

For international travel, the program additionally checks:

* Passport availability
* VISA availability

If the user does not have a passport or valid VISA, the booking process stops.

---

###  Passenger Details

The user is asked to enter:

* Name
* Age
* Gender
* Mobile number
* Journey date

---

###  Travel Class

The user can select:

1. Economy
2. Premium Economy
3. Business
4. First Class

Different classes apply different additional charges.

---

###  Seat Selection

The available seat preferences are:

1. Window
2. Aisle
3. Middle

Additional charges are applied depending on the selected seat.

---

###  Meal Selection

The user can select:

1. Non-Veg
2. Veg
3. Vegan
4. No Meal

Each meal option has its corresponding charge.

---

###  Baggage Selection

The user can choose whether they have extra baggage.

Additional baggage charges are applied when selected.

---

###  Price Calculation

The final ticket price is calculated based on multiple components:

```text
Base Flight Price
        +
Class Charge
        +
Seat Charge
        +
Meal Charge
        +
Baggage Charge
        +
GST
        -
Discount (when applicable)
        =
Final Ticket Price
```

The project therefore provides practice with arithmetic operations combined with conditional statements.

---

###  Ticket Confirmation

After successful payment, the program displays:

* Passenger details
* Flight details
* Journey date
* Class
* Seat
* Meal
* Baggage charge
* GST
* Payment status
* Total amount
* Booking status

The booking status is displayed as:

```text
Booking Status : CONFIRMED
```

---

##  Technologies Used

* **Python**
* Python `input()`
* Conditional statements
* Lists
* Variables
* Arithmetic operators
* String formatting
* Basic input validation

No database or external API is used in the current version.

---

##  Project Structure

```text
flight-ticket-booking-system/
│
├── flight_booking.py
└── README.md
```

### `flight_booking_app.py`

Contains the complete Python source code for the flight ticket booking system.

### `README.md`

Contains the project documentation, features, learning objectives, and instructions.

---

##  How to Run

### Step 1: Install Python

Make sure Python is installed on your computer.

Check the installed version using:

```bash
python --version
```

or:

```bash
python3 --version
```

---

### Step 2: Clone the Repository

```bash
git clone https://github.com/Prajnavi/flight-ticket-booking-system.git
```

---

### Step 3: Open the Project

```bash
cd flight-ticket-booking-system
```

---

### Step 4: Run the Program

```bash
python flight_booking_app.py
```

---

##  Demo Login Credentials

The current version uses dummy credentials for testing the login condition.

```text
User ID: user123
Password: user123
```

These are **not real credentials** and are included only to validate the login.

---

##  Example Program Flow

A typical booking flow is:

```text
Start
  |
Login
  |
Select Flight Type
  |
Domestic / International
  |
Select Flight
  |
Enter Passenger Details
  |
Select Class
  |
Select Seat
  |
Select Meal
  |
Select Baggage
  |
Calculate Price
  |
Select Payment Method
  |
Confirm Booking
  |
Display Ticket
  |
End
```

---

##  Python Concepts Used

This project helped me practice:

* Variables
* Lists
* User input
* Type conversion
* `if`
* `if-else`
* `if-elif-else`
* Nested `if` statements
* Comparison operators
* Logical operators
* Membership operators
* Arithmetic operations
* String formatting
* Basic input validation

---

##  Why I Created This Project

I created this project as part of my **Python learning process**, particularly while learning **conditional statements**.

Instead of practicing conditions only with small examples, I wanted to apply them to a larger scenario where multiple decisions affect the program flow.

This project helped me understand how conditional statements can be combined to build a complete console-based application.

---

##  Current Limitations

This is a learning project, so the current version has several limitations:

* No database
* No real user authentication
* No real payment gateway
* No real flight API
* Flight information is predefined
* Seat numbers are sample values
* Passenger information is not permanently stored
* Input validation can be improved
* The code contains repeated sections
* The program currently focuses mainly on conditional logic


---

##  Future Improvements

Possible future improvements include:

* Convert repeated code into functions
* Improve input validation
* Add loops for repeated booking attempts
* Add exception handling
* Add file handling
* Store booking information in files
* Introduce Object-Oriented Programming
* Add a database
* Improve authentication
* Add booking cancellation
* Add multiple passengers
* Generate a proper ticket/receipt
* Add more flight options
* Improve the overall user experience


---

### Version 1 – Conditional Statements

Current focus:

```text
if
if-else
if-elif-else
nested conditions
input validation
calculations
```

### Future Versions


```text
Conditional Statements
        |
Loops
        |
Functions
        |
Exception Handling
        |
File Handling
        |
Object-Oriented Programming
        |
Database
        |
Advanced Application
```

---

##  Author

Name : *Prajnavi*
Email : *prajnvimuniyal@gmail.com*


---

##  Disclaimer

This project is created for **learning purposes**.

It does not represent a real airline booking system and the flight information, prices, login credentials, payment process, and passenger details are sample/demo data.

---

