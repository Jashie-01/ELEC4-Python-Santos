# Full Name: Jasmine De Leon Santos
# Section: IV-BSIT-B
# Activity: P6 - Recursion Toolkit
# Date: December 5, 2026


def show_menu():
    print("\n====== RECURSION TOOLKIT ======\n")
    print("(A) Factorial")
    print("(B) Fibonacci")
    print("(C) Sum of numbers")
    print("(D) Search a list")
    print("(X) Exit")


def main():
    while True:
        show_menu()
        choice = input("\nWhat would you like to do? (Enter a letter A, B, C, D, or X): ")
        if choice == "A":
            run_factorial()
        elif choice == "B":
            run_fibonacci()
        elif choice == "C":
            run_sum_numbers()
        elif choice == "D":
            run_search()
        elif choice == "X":
            break
        else:
            print("\n>> Invalid input. Please enter (A, B, C, D, or X) only.")


def run_factorial():                    # this is what shows when the user chooses option A
    n = get_number("\nEnter a number: ")
    print(f"\n>> {n}! = {factorial(n)}")

# (Base case) when n is 0, return 1.
# (Recursive call) n * factorial(n - 1)
def factorial(n):                       # function of calculating factorial
    if n == 0:
        return 1
    return n * factorial(n - 1)


def run_fibonacci():                    # this is what shows when the user chooses option B
    n = get_number("\nHow many terms do you want? ")
    if n == 0:
        print("\n>> Please enter 1 or higher.")
        return

    terms = []
    for i in range(1, n + 1):           # this loop is outside the recursive function
        terms.append(fibonacci(i))

    print(f"\n>> First {n} terms: {terms}")
    print(f">> Fibonacci number {n} = {fibonacci(n)}")

# (Base case) when n is 1, return 0 (term 1), and when n is 2, return 1 (term 2).
# (Recursive call) fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):                       # function of calculating fibonacci
    if n == 1:
        return 0
    if n == 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def run_sum_numbers():                  # this is what shows when the user chooses option C
    n = get_number("\nEnter a number: ")
    print(f"\n>> Sum of 1 to {n} = {sum_numbers(n)}")

# (Base case) when n is 0, return 0.
# (Recursive call) n + sum_numbers(n - 1)
def sum_numbers(n):                     # function of calculating sum of numbers
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


def run_search():                       # this is what shows when the user chooses option D
    items = input("\nEnter the items (separated by spaces): ").split()
    target = input(">> Search for: ")
    print(f"\n>> {target} found in the list? {search(items, target)}")


# (Base case) index reaches the end (False) or the item at index is the target (True).
# (Recursive call) search(items, target, index + 1) checks the next position.
def search(items, target, index=0):    # function of searching a list recursively
    if index == len(items):          # (Base case) reached the end, not found
        return False
    if items[index] == target:       # (Base case) found the target
        return True
    return search(items, target, index + 1)   # (Recursive call) check the next position


def get_number(message):
    while True:
        text = input(message)
        if text.isdigit():
            return int(text)
        print("\n>> Invalid input. Please enter a whole number (0 or higher).\n")


main()