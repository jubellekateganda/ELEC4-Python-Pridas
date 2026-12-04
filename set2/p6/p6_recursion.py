# Full name: Jubelle Kate Pridas
# Section: IV-BSIT C
# Activity code: P6 - Recursion Toolkit
# Date: December 4, 2026


# Base case: n=0 o 1, return 1. Recursive call: factorial(n-1).
def factorial(n):
    if n < 0:
        raise ValueError("Use zero or a positive integer.")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case: n=0 o 1, return n. Recursive calls: fibonacci(n-1) at fibonacci(n-2).
def fibonacci(n):
    if n < 0:
        raise ValueError("Use zero or a positive integer.")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: n=0, return 0. Recursive call: sum_numbers(n-1).
def sum_numbers(n):
    if n < 0:
        raise ValueError("Use zero or a positive integer.")
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base cases: dulo ng list=False, match=True. Recursive call: search sa next position.
def search(items, target, position=0):
    if position >= len(items):
        return False
    if items[position] == target:
        return True
    return search(items, target, position + 1)


def ask_number(maximum):
    while True:
        try:
            value = int(input(f"Enter n (0-{maximum}): "))
            if 0 <= value <= maximum:
                return value
        except ValueError:
            pass
        print(f"Enter a whole number from 0 to {maximum}.")


def main():
    print("P6 - Recursion Toolkit")
    print("Jubelle Kate Pridas | IV-BSIT C")

    while True:
        print("\n1. Factorial | 2. Fibonacci | 3. Sum | 4. Search | 5. Exit")
        choice = input("Choose an option: ").strip()
        if choice in ("1", "2", "3"):
            maximum = 30 if choice == "2" else 100
            number = ask_number(maximum)
            if choice == "1":
                print(f"Factorial({number}) = {factorial(number)}")
            elif choice == "2":
                print(f"Fibonacci({number}) = {fibonacci(number)}")
                # Display loop lang ito; walang loop sa recursive functions.
                terms = []
                for index in range(number):
                    terms.append(fibonacci(index))
                print(f"First {number} terms from F(0): {terms}")
            else:
                print(f"Sum from 1 to {number} = {sum_numbers(number)}")
        elif choice == "4":
            values = input("Items separated by commas: ")
            items = []
            for value in values.split(","):
                value = value.strip()
                if value:
                    items.append(value)
            if len(items) > 100:
                print("Use at most 100 items.")
                continue
            target = input("Target (case-sensitive): ").strip()
            print(f"Found: {search(items, target)}")
        elif choice == "5":
            print("Recursion toolkit closed.")
            return
        else:
            print("Invalid choice. Choose 1 to 5.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nRecursion toolkit closed.")

# Sanggunian: Python documentation (recursive functions).
# Draft at testing assistance: OpenAI ChatGPT; review at i-run bago isumite.
