"""Kaprekar's constant (6174) calculator.

This script implements Kaprekar's routine for 4-digit numbers:
1. Take any 4-digit number with at least two distinct digits.
2. Rearrange the digits to form the largest and smallest possible numbers.
3. Subtract the smaller from the larger.
4. Repeat until the result is 6174 (Kaprekar's constant).
"""

from __future__ import annotations
import sys


KAPREKAR_CONSTANT = "6174"


def is_valid(num: str) -> bool:
    """Return True if num is a 4-digit string with at least two unique digits."""
    return len(num) == 4 and num.isdigit() and len(set(num)) > 1


def kaprekar_step(n: str) -> str:
    """Perform a single step of Kaprekar's routine on a 4-digit string."""
    desc = int("".join(sorted(n, reverse=True)))
    asc = int("".join(sorted(n)))
    result = desc - asc
    # Ensure result is 4 digits with leading zeros (e.g., 3087, 0009)
    return str(result).zfill(4)


def run_kaprekar(num: str, verbose: bool = True) -> int:
    """Run Kaprekar's routine starting from `num`.

    Args:
        num: A 4-digit string with at least two unique digits.
        verbose: If True, prints each step.

    Returns:
        The number of steps it took to reach 6174.
    """
    steps = 0

    while num != KAPREKAR_CONSTANT:
        x = "".join(sorted(num, reverse=True))
        y = "".join(sorted(num))
        new_num = kaprekar_step(num)

        if verbose:
            print(f"{x} - {y} = {new_num}")

        num = new_num
        steps += 1

    if verbose:
        print(f"You've reached Kaprekar's constant in {steps} steps!")
    return steps


def prompt_for_number() -> str:
    """Prompt the user for a valid 4-digit number."""
    while True:
        num = input(
            "Enter a 4-digit number (at least two different digits): "
        ).strip()
        if is_valid(num):
            return num
        print("Invalid input. Please try again.")


def main() -> None:
    """Entry point when running as a script.

    Optional:
        You can pass the starting number as a command-line argument:

        python3 kc.py 1224
    """
    if len(sys.argv) == 2:
        candidate = sys.argv[1]
        if not is_valid(candidate):
            print("Error: argument must be a 4-digit number with at least "
                  "two different digits.")
            sys.exit(1)
        num = candidate
    else:
        num = prompt_for_number()

    run_kaprekar(num)


if __name__ == "__main__":
    main()
