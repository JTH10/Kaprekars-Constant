# Kaprekar's Constant Calculator

A small Python program that demonstrates Kaprekar's routine for the famous
number **6174** (Kaprekar's constant).

---

## What Is Kaprekar's Constant?

Kaprekar's constant, named after Indian mathematician D. R. Kaprekar, refers
to the number **6174**, which emerges from a simple yet surprising process
known as *Kaprekar's routine*.

The routine works as follows:

1. Start with any **four-digit number** that has **at least two different digits**.
2. Rearrange its digits to form the **largest** and **smallest** possible numbers.
3. Subtract the smaller number from the larger.
4. Repeat the process with the result.

No matter which valid number you choose, the routine always reaches **6174**
within at most seven iterations. Once 6174 is reached, it becomes stable:

> 7641 − 1467 = 6174 → repeats indefinitely

This project implements Kaprekar’s routine programmatically and shows how a
simple iterative algorithm can reveal interesting mathematical properties.

---

## Project Goals

- Implement a classic number-theory algorithm in Python
- Practice clean, readable code and input validation
- Create a simple, user-friendly command-line interface

---

## Prerequisites

- Python **3.8+**

Download Python from:  
https://www.python.org/downloads/

---

## Usage

Clone the repository and run the script:

    git clone https://github.com/JTH10/Kaprekars-Constant.git
    cd Kaprekars-Constant
    python3 kc.py

You will be prompted to enter a four-digit number. The program will:

1. Rearrange the digits in ascending and descending order  
2. Subtract the smaller from the larger  
3. Display each step of the routine  
4. Continue until reaching Kaprekar's constant (6174)  

You can also pass the starting number as a command-line argument:

    python3 kc.py 1224

---

## Example Output

    Enter a 4-digit number (at least two different digits): 1224
    4221 - 1224 = 2997
    9972 - 2799 = 7173
    7731 - 1377 = 6354
    6543 - 3456 = 3087
    8730 - 0378 = 8352
    8532 - 2358 = 6174
    You've reached Kaprekar's constant in 6 steps!

---

## Input Constraints

- The number must be **four digits** (e.g., `0123`, `1224`)  
- It must contain **at least two different digits**  

Numbers with all identical digits (e.g., `1111`, `9999`) always subtract to
zero instead of reaching 6174, so they are not valid starting values.

---

## License

MIT License.  
See `LICENSE` for details.
