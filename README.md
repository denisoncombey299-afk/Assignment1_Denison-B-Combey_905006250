# Assignment1_Denison-B-Combey_905006250
# Sales Calculator

## Overview
The Sales Calculator is a beginner-friendly Python program that allows users to record product sales, calculate the total sales amount, and classify each sale as High, Medium, or Low based on predefined sales thresholds.

This project demonstrates the use of Python fundamentals such as variables, user input, loops, arithmetic operations, and conditional statements.

## Features
- Enter multiple product records.
- Calculate total sales automatically.
- Display sales information.
- Categorize sales into:
  - 📈 High Sales (1000 and above)
  - 📊 Medium Sales (500–999.99)
  - 📉 Low Sales (Below 500)
- Exit the program by typing `stop`.

## Technologies Used
- Python 3

## How It Works
1. The program displays the Sales Calculator title.
2. The user enters a product name.
3. If the user types `stop`, the program ends.
4. Otherwise, the user enters:
   - Product number
   - Quantity sold
   - Price per item
5. The program calculates the total sales using:

   Total = Quantity × Price

6. The sales record is displayed.
7. The total is classified as:
   - High Sales if total ≥ 1000
   - Medium Sales if total ≥ 500
   - Low Sales if total < 500
8. The program repeats until the user enters `stop`.

## Example Output

>>>>>>>>>> SALES CALCULATOR >>>>>>>>>>

product name: Laptop
Enter Product number: 101
Enter quantity sold: 5
Enter price: 250

========= SALES RECORD =========
Product name: Laptop
Product number: 101
Quantity: 5
Total sold: 1250.0
Status: HIGH SALES

## Learning Objectives
This project demonstrates:
- Variables
- User input (`input()`)
- Output (`print()`)
- While loops
- Conditional statements (`if`, `elif`, `else`)
- Arithmetic operations
- Type conversion (`int()`, `float()`)

## Author
Created by **Denison Combey**.
