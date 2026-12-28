# Smart Canteen Management System

A simple menu-driven food ordering and billing application written in core Python. It runs in the console.

## Features

- Display the food menu with prices
- Order food by item number and quantity
- View the bill with the total amount
- Pay by Cash, UPI or Card (simulated)
- Cancel the current order
- Input validation for wrong choices and non-number input

## Menu

| No. | Item    | Price (Rs.) |
|-----|---------|-------------|
| 1   | Idly    | 30          |
| 2   | Dosa    | 40          |
| 3   | Poori   | 35          |
| 4   | Meals   | 80          |
| 5   | Biryani | 120         |

## Requirements

- Python 3
- No external libraries

## How to Run

Download or clone this repository, open a terminal in the project folder and run:

```bash
python Smart_Canteen_Management_System.py
```

On some systems, use `python3` instead of `python`.

## Usage

The program shows this main menu until you choose Exit:

```text
===== SMART CANTEEN =====
1. Display Food Menu
2. Order Food
3. View Bill
4. Payment Method
5. Cancel Order
6. Exit
```

Sample bill after ordering 2 Idly and 1 Dosa:

```text
------ YOUR BILL ------
Idly x 2 = 60
Dosa x 1 = 40
-----------------------
Total Amount: Rs. 100
```

## Python Concepts Used

- Class and object
- Constructor (`__init__`)
- Dictionary and list
- Conditional statements (`if` / `elif` / `else`)
- `for` and `while` loops
- Methods
- Exception handling (`try` / `except`)

## Limitations

- Orders are stored only while the program is running.
- Payments are simulated. No bank or payment service is connected and no money is transferred.
- UPI checks only that the ID is not empty. Card checks only that four digits are entered.

## Future Enhancements

- Customer login and an administrator menu
- Database for menu and order records
- Graphical user interface
- Secure payment gateway integration

## Author

G. Hari Naga Pavan Sairam
