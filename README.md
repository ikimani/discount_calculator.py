Week 3 Assignment — Discount Calculator

Author: Hadassa Wangari Kimani

Description

This is a small Python program that calculates the final price of an item after applying a discount. The discount is applied only when the discount percentage is 20% or higher. If the discount is less than 20%, the original price is returned unchanged.

Files in this repository

week_3_assignment.py — main Python program (required)

README.md — this file (copy/paste into the repo root)

Requirements

Python 3.7 or newer (3.8+ recommended)

How to run (local)

Open a terminal (Command Prompt / PowerShell on Windows, Terminal on macOS/Linux).

cd to the folder that contains week_3_assignment.py.

Run the program:

python week_3_assignment.py

(If your system uses python3 instead of python, run: python3 week_3_assignment.py.)

Follow the prompts to enter the original price and discount percentage.

Example runs (expected output)

Case 1 (discount > 20%)

Input:
Enter the original price of the item: 100
Enter the discount percentage: 25

Expected output:
Discount applied! Final price: $75.00

Case 2 (discount < 20%)

Input:
Enter the original price of the item: 200
Enter the discount percentage: 10

Expected output:
No discount applied. Final price: $200.00

Case 3 (discount == 20%)

Input:
Enter the original price of the item: 50
Enter the discount percentage: 20

Expected output:
Discount applied! Final price: $40.00
