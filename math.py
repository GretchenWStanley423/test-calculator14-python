"""
=============================================================
              PYTHON CALCULATOR — EDUCATIONAL PROJECT
=============================================================

Description:
    A fully-featured console calculator written in Python.
    This file is designed for teaching: it contains extensive
    comments, examples, and explanations so that a beginner
    programmer can understand every single line.

Topics covered in this file:
    1.  Functions (def)
    2.  Conditional statements (if / elif / else)
    3.  Loops (while)
    4.  Error handling (try / except)
    5.  User interaction (input / print)
    6.  Mathematical operations
    7.  Recursion (factorial)
    8.  Dictionaries (dict) — operation menu
    9.  String formatting (f-strings)
    10. Importing modules (math)
    11. Lambda functions
    12. Lists and history tracking

=============================================================
"""

# ──────────────────────────────────────────────────────────
# IMPORTING MODULES
# ──────────────────────────────────────────────────────────
# The 'math' module contains ready-made mathematical functions:
#   math.sqrt()  — square root
#   math.pi      — the number π (3.14159...)
#   math.log()   — logarithm
#   math.sin()   — sine
#   math.cos()   — cosine
#   math.tan()   — tangent
#   math.e       — Euler's number (2.71828...)
# We use "import math" so we can access all of these.
import math


# ===========================================================
# SECTION 1: BASIC ARITHMETIC OPERATIONS
# ===========================================================
# Each operation is placed in its own separate function.
# This is called the "Single Responsibility Principle":
# every function does ONE specific thing.
#
# Why functions at all?
#   - Reusability: write once, use many times
#   - Readability: code reads like plain English
#   - Testability: easy to test each piece individually

def add(a, b):
    """
    Adds two numbers and returns the result.

    Parameters:
        a (float): first number (addend)
        b (float): second number (addend)

    Returns:
        float: the sum of a and b

    Example:
        >>> add(3, 4)
        7
        >>> add(-1, 5)
        4
    """
    # The + operator adds numbers together.
    # Note: for strings, + does something different — it concatenates!
    #   "Hello" + " World" → "Hello World"
    result = a + b
    return result   # 'return' sends the value back to whoever called this function


def subtract(a, b):
    """
    Subtracts b from a.

    Parameters:
        a (float): the number to subtract from (minuend)
        b (float): the number to subtract (subtrahend)

    Returns:
        float: the difference a - b

    Example:
        >>> subtract(10, 3)
        7
    """
    result = a - b
    return result


def multiply(a, b):
    """
    Multiplies two numbers together.

    Parameters:
        a (float): first factor
        b (float): second factor

    Returns:
        float: the product a * b

    Example:
        >>> multiply(6, 7)
        42
    """
    result = a * b
    return result


def divide(a, b):
    """
    Divides a by b.

    IMPORTANT: Division by zero is mathematically impossible.
    So we check: if b == 0, we print an error and return None.

    In Python, the / operator ALWAYS returns a float:
        7 / 2  →  3.5   (not 3, like in some other languages!)

    Parameters:
        a (float): the dividend
        b (float): the divisor

    Returns:
        float or None: the quotient, or None if b is zero

    Example:
        >>> divide(10, 4)
        2.5
        >>> divide(5, 0)
        None   (and prints an error message)
    """
    # Guard clause: check for division by zero BEFORE doing the math
    if b == 0:
        # None is a special Python value meaning "nothing" or "no result"
        print("  WARNING: Cannot divide by zero!")
        return None

    result = a / b
    return result


def floor_divide(a, b):
    """
    Performs floor (integer) division — discards the decimal part.

    The // operator rounds DOWN to the nearest whole number.
        7 // 2  →  3   (NOT 3.5)
       -7 // 2  →  -4  (rounds DOWN, not toward zero!)

    This is useful when you need a whole-number answer,
    for example: "how many full boxes of 12 fit in 50 items?" → 50 // 12 = 4

    Parameters:
        a (float): dividend
        b (float): divisor

    Returns:
        int or None
    """
    if b == 0:
        print("  WARNING: Cannot divide by zero!")
        return None

    result = a // b
    return result


def modulo(a, b):
    """
    Returns the remainder after dividing a by b.

    The % operator is called "modulo" or "mod".
        7 % 3  →  1   (because 7 = 3*2 + 1, remainder is 1)
       10 % 5  →  0   (divides evenly, no remainder)

    Common uses:
        - Check if a number is even:   n % 2 == 0
        - Get the last digit:          n % 10
        - Wrap around (e.g., clock):   hour % 24

    Parameters:
        a (float): dividend
        b (float): divisor

    Returns:
        float or None
    """
    if b == 0:
        print("  WARNING: Cannot divide by zero!")
        return None

    result = a % b
    return result


def power(a, b):
    """
    Raises a to the power of b.

    In Python, ** is the exponentiation operator.
        2 ** 10   →  1024
        9 ** 0.5  →  3.0   (square root, since x^0.5 = sqrt(x))
        2 ** -1   →  0.5   (negative exponent = fraction)

    Parameters:
        a (float): the base
        b (float): the exponent

    Returns:
        float: a raised to the power b

    Example:
        >>> power(2, 8)
        256
    """
    # ** works with fractional and negative exponents too!
    result = a ** b
    return result


# ===========================================================
# SECTION 2: ADVANCED MATHEMATICAL FUNCTIONS
# ===========================================================

def square_root(a):
    """
    Calculates the square root of a number.

    We use math.sqrt() from the math module.
    The square root of a negative number is not a real number
    (it would be imaginary), so we check the sign first.

    Mathematical definition:
        sqrt(a) = x  such that  x * x = a
        sqrt(9) = 3, because 3 * 3 = 9

    Parameters:
        a (float): the number to take the root of

    Returns:
        float or None

    Example:
        >>> square_root(25)
        5.0
        >>> square_root(-1)
        None  (and prints an error)
    """
    if a < 0:
        print("  WARNING: Square root of a negative number is not a real number!")
        return None

    result = math.sqrt(a)
    return result


def logarithm(a, base=10):
    """
    Calculates the logarithm of 'a' with a given base.

    Definition:
        log_base(a) = x  means  base^x = a
        log10(1000) = 3  because  10^3 = 1000
        log2(8)     = 3  because  2^3  = 8

    The natural logarithm uses base = e (Euler's number ~= 2.718).

    Default base is 10 (the "common" logarithm).

    Parameters:
        a    (float): the argument — must be greater than 0
        base (float): the base — must be > 0 and not equal to 1

    Returns:
        float or None
    """
    if a <= 0:
        print("  WARNING: Logarithm is only defined for positive numbers!")
        return None

    if base <= 0 or base == 1:
        print("  WARNING: Logarithm base must be > 0 and not equal to 1!")
        return None

    # math.log(x, base) computes the logarithm of x in the given base
    result = math.log(a, base)
    return result


def factorial(n):
    """
    Calculates the factorial of n, written as n!

    Definition:
        n! = n * (n-1) * (n-2) * ... * 2 * 1
        5!  = 5 * 4 * 3 * 2 * 1 = 120
        0!  = 1  (by mathematical convention)

    ★ This function uses RECURSION — it calls itself!

    How recursion works here:
        factorial(5)
          = 5 * factorial(4)
               = 4 * factorial(3)
                    = 3 * factorial(2)
                         = 2 * factorial(1)
                              = 1 * factorial(0)
                                   = 1   ← BASE CASE (stops here)

    Every recursive function MUST have:
        1. A BASE CASE that stops the recursion
        2. A RECURSIVE CASE that moves toward the base case

    Parameters:
        n (int): a non-negative integer

    Returns:
        int or None
    """
    # Validate the input
    if not isinstance(n, (int, float)) or n < 0:
        print("  WARNING: Factorial is only defined for non-negative integers!")
        return None

    # Convert float like 5.0 to int 5
    n = int(n)

    # BASE CASE: 0! = 1
    # Without this, the recursion would loop forever!
    if n == 0:
        return 1

    # RECURSIVE CASE: n! = n * (n-1)!
    # The function calls ITSELF with a smaller argument.
    return n * factorial(n - 1)


def trigonometry(angle_degrees, func_name):
    """
    Calculates a trigonometric function of an angle.

    We accept the angle in DEGREES (more familiar for students).
    But Python's math module works in RADIANS, so we convert:

        radians = degrees * pi / 180

    Quick reference:
        sin(0 deg) = 0,   sin(90 deg) = 1
        cos(0 deg) = 1,   cos(90 deg) = 0
        tan(45 deg) = 1,  tan(90 deg) = undefined!

    Parameters:
        angle_degrees (float): the angle in degrees
        func_name     (str):   "sin", "cos", or "tan"

    Returns:
        float or None
    """
    # Convert degrees to radians using math.radians()
    # This is the same as: angle_degrees * math.pi / 180
    angle_radians = math.radians(angle_degrees)

    if func_name == "sin":
        return math.sin(angle_radians)

    elif func_name == "cos":
        return math.cos(angle_radians)

    elif func_name == "tan":
        # tan(90 deg) is undefined because cos(90 deg) = 0, and we'd divide by zero.
        # We use a tiny threshold (1e-10) to handle floating-point imprecision.
        if abs(math.cos(angle_radians)) < 1e-10:
            print(f"  WARNING: tan({angle_degrees} deg) is undefined!")
            return None
        return math.tan(angle_radians)

    else:
        print(f"  WARNING: Unknown function '{func_name}'")
        return None


# ===========================================================
# SECTION 3: HELPER / UTILITY FUNCTIONS
# ===========================================================

def get_number(prompt):
    """
    Asks the user to enter a number, with full error handling.

    The Problem:
        input() ALWAYS returns a STRING.
        We need a NUMBER. We use float() to convert.
        But if the user types "abc", float("abc") raises a ValueError.
        We CATCH that error with try/except and ask again.

    This is an example of a "validation loop":
        Keep asking until we get valid input.

    Parameters:
        prompt (str): the message shown to the user

    Returns:
        float: the number the user typed
    """
    while True:         # Infinite loop — keeps going until 'return'
        try:
            # .strip() removes any leading/trailing whitespace
            number = float(input(prompt).strip())
            return number   # Success! Exit the loop and return the value.

        except ValueError:
            # ValueError is raised when float() can't parse the string.
            # Example: float("hello") → ValueError
            print("  Please enter a valid number (e.g. 42 or 3.14)")


def display_result(operator, a, b, result):
    """
    Neatly formats and prints the result of an operation.

    Parameters:
        operator (str):   the symbol of the operation (+, -, etc.)
        a        (float): first operand
        b        (float): second operand, or None for unary operations
        result   (float): the answer
    """
    # f-strings (f"...") let us embed variables directly in a string.
    # {result:.10g} means: up to 10 significant digits, no trailing zeros.
    #   3.1415926535 → "3.141592654"
    #   100.0        → "100"

    print("\n" + "─" * 42)

    if b is not None:
        # Binary operation (two numbers): a OP b = result
        print(f"  {a} {operator} {b} = {result:.10g}")
    else:
        # Unary operation (one number): OP(a) = result
        print(f"  {operator}({a}) = {result:.10g}")

    print("─" * 42 + "\n")


def show_menu():
    """
    Prints the main menu to the screen.
    Extracted into its own function to avoid repeating code.
    (DRY principle: Don't Repeat Yourself)
    """
    print("""
╔════════════════════════════════════════════╗
║         🧮  PYTHON  CALCULATOR  🧮         ║
╠════════════════════════════════════════════╣
║  BASIC OPERATIONS:                         ║
║   1  →  Addition           (a + b)         ║
║   2  →  Subtraction        (a - b)         ║
║   3  →  Multiplication     (a * b)         ║
║   4  →  Division           (a / b)         ║
║   5  →  Floor Division     (a // b)        ║
║   6  →  Modulo             (a % b)         ║
║   7  →  Exponentiation     (a ** b)        ║
╠════════════════════════════════════════════╣
║  ADVANCED FUNCTIONS:                       ║
║   8  →  Square Root        sqrt(a)         ║
║   9  →  Logarithm          log_base(a)     ║
║   10 →  Factorial          n!              ║
║   11 →  Sine               sin(a deg)      ║
║   12 →  Cosine             cos(a deg)      ║
║   13 →  Tangent            tan(a deg)      ║
╠════════════════════════════════════════════╣
║   h  →  Show history                       ║
║   0  →  Exit                               ║
╚════════════════════════════════════════════╝
""")


# ===========================================================
# SECTION 4: OPERATIONS DICTIONARY
# ===========================================================
# A dictionary (dict) stores data as key → value pairs.
# Here the key is the menu number (a string),
# and the value is another dict with operation details.
#
# Why a dictionary instead of a long if/elif chain?
#   - Cleaner and shorter code
#   - Easy to add new operations later
#   - Lookup is O(1) — instant, regardless of size
#
# Syntax:
#   my_dict = {"key1": value1, "key2": value2}
#   my_dict["key1"]  →  value1

OPERATIONS = {
    "1":  {"name": "Addition",          "symbol": "+",    "type": "binary"},
    "2":  {"name": "Subtraction",       "symbol": "-",    "type": "binary"},
    "3":  {"name": "Multiplication",    "symbol": "*",    "type": "binary"},
    "4":  {"name": "Division",          "symbol": "/",    "type": "binary"},
    "5":  {"name": "Floor Division",    "symbol": "//",   "type": "binary"},
    "6":  {"name": "Modulo",            "symbol": "%",    "type": "binary"},
    "7":  {"name": "Exponentiation",    "symbol": "**",   "type": "binary"},
    "8":  {"name": "Square Root",       "symbol": "sqrt", "type": "unary"},
    "9":  {"name": "Logarithm",         "symbol": "log",  "type": "log"},
    "10": {"name": "Factorial",         "symbol": "fact", "type": "unary"},
    "11": {"name": "Sine",              "symbol": "sin",  "type": "trig"},
    "12": {"name": "Cosine",            "symbol": "cos",  "type": "trig"},
    "13": {"name": "Tangent",           "symbol": "tan",  "type": "trig"},
}


# ===========================================================
# SECTION 5: CALCULATION HISTORY
# ===========================================================
# A list is an ordered, mutable collection of items.
#
# Common list operations:
#   my_list = []           # empty list
#   my_list.append(x)      # add x to the END
#   my_list.pop(0)         # remove and return the FIRST item
#   my_list[0]             # access first item (index 0)
#   my_list[-1]            # access last item (negative index!)
#   len(my_list)           # number of items
#
# We store strings like "3 + 4 = 7" for each calculation.

calculation_history = []    # Empty list — grows as the user calculates


def add_to_history(entry):
    """
    Adds a calculation record to the history list.
    Keeps at most 20 entries (removes the oldest when full).

    Parameters:
        entry (str): a string like "3 + 4 = 7"
    """
    calculation_history.append(entry)

    # If we have more than 20 entries, remove the oldest one (index 0).
    # pop(0) removes and returns the element at index 0.
    if len(calculation_history) > 20:
        calculation_history.pop(0)


def show_history():
    """
    Prints all entries in the history list.
    """
    # An empty list is "falsy" in Python.
    # 'not []' evaluates to True, so 'not calculation_history'
    # is True when the list is empty.
    if not calculation_history:
        print("  History is empty.\n")
        return

    print("\n  Calculation History:")
    print("  " + "─" * 38)

    # enumerate() gives us BOTH the index AND the value in one loop.
    # start=1 makes numbering begin at 1 instead of 0.
    for number, entry in enumerate(calculation_history, start=1):
        # :2d → integer padded to 2 characters: " 1", " 9", "10"
        print(f"  {number:2d}. {entry}")

    print("  " + "─" * 38 + "\n")


# ===========================================================
# SECTION 6: CORE CALCULATOR LOGIC
# ===========================================================

def run_operation(choice):
    """
    Executes the operation selected by the user.

    Gets the operation type, asks for the required numbers,
    calls the right function, displays the result, and saves
    the record to history.

    Parameters:
        choice (str): the menu number the user entered (e.g. "1")
    """

    # Look up the operation details in our OPERATIONS dictionary
    operation  = OPERATIONS[choice]
    op_type    = operation["type"]
    symbol     = operation["symbol"]

    result        = None    # Will hold the answer
    history_entry = ""      # Will hold the text for history

    # ── BINARY operations: need TWO numbers ──────────────────
    if op_type == "binary":
        print(f"\n  >>  {operation['name']}")
        a = get_number("  Enter first number:  ")
        b = get_number("  Enter second number: ")

        # Instead of a long if/elif chain, we use a DICTIONARY OF LAMBDAS.
        #
        # What is a lambda?
        #   A lambda is a short anonymous (nameless) function:
        #       lambda: expression
        #
        #   Example:
        #       f = lambda: add(a, b)
        #       f()   →  calls add(a, b) and returns the result
        #
        #   It is equivalent to writing:
        #       def f():
        #           return add(a, b)
        #
        # By mapping each menu choice to a lambda, we avoid
        # writing 7 separate if/elif branches.

        function_map = {
            "1": lambda: add(a, b),
            "2": lambda: subtract(a, b),
            "3": lambda: multiply(a, b),
            "4": lambda: divide(a, b),
            "5": lambda: floor_divide(a, b),
            "6": lambda: modulo(a, b),
            "7": lambda: power(a, b),
        }

        # Call the lambda that corresponds to the user's choice
        result = function_map[choice]()

        if result is not None:
            display_result(symbol, a, b, result)
            history_entry = f"{a} {symbol} {b} = {result:.10g}"

    # ── UNARY operations: need ONE number ────────────────────
    elif op_type == "unary":
        print(f"\n  >>  {operation['name']}")
        a = get_number("  Enter number: ")

        if choice == "8":
            result = square_root(a)
        elif choice == "10":
            result = factorial(a)

        if result is not None:
            display_result(symbol, a, None, result)
            history_entry = f"{symbol}({a}) = {result:.10g}"

    # ── LOGARITHM: special case (needs base input) ───────────
    elif op_type == "log":
        print(f"\n  >>  {operation['name']}")
        a = get_number("  Enter the number (argument): ")

        print("  Enter the base (press Enter for base 10, type 'e' for natural log):")
        base_input = input("  Base: ").strip()

        # Parse the base — handle empty input, "e", or a regular number
        if base_input == "" or base_input == "10":
            base = 10
        elif base_input.lower() == "e":
            base = math.e       # Euler's number e ≈ 2.71828
        else:
            try:
                base = float(base_input)
            except ValueError:
                print("  Invalid base. Using base 10.")
                base = 10

        result = logarithm(a, base)

        if result is not None:
            base_label = "e" if base == math.e else str(base)
            display_result(f"log_{base_label}", a, None, result)
            history_entry = f"log_{base_label}({a}) = {result:.10g}"

    # ── TRIGONOMETRIC functions ───────────────────────────────
    elif op_type == "trig":
        print(f"\n  >>  {operation['name']}")
        a = get_number("  Enter angle in degrees: ")

        # Map the menu choice number to the function name string
        trig_names = {"11": "sin", "12": "cos", "13": "tan"}
        func_name  = trig_names[choice]

        result = trigonometry(a, func_name)

        if result is not None:
            # Round near-zero values caused by floating-point imprecision.
            # Example: cos(90 deg) gives 6.12e-17 instead of exactly 0.
            # Any number smaller than 1e-10 is essentially zero for us.
            if abs(result) < 1e-10:
                result = 0.0

            display_result(symbol, a, None, result)
            history_entry = f"{symbol}({a} deg) = {result:.10g}"

    # Save to history (only if we produced a valid result)
    if history_entry:
        add_to_history(history_entry)


# ===========================================================
# SECTION 7: MAIN FUNCTION — ENTRY POINT
# ===========================================================

def main():
    """
    The main function — controls the overall flow of the program.

    Contains the main loop that keeps the calculator running
    until the user decides to exit.
    """

    print("\n" + "=" * 44)
    print("  Welcome to the Python Educational Calculator!")
    print("=" * 44)
    print("  Type 'h' to view history.")
    print("  Type '0' to exit.\n")

    # ── Main program loop ──────────────────────────────────────
    # 'while True' creates an infinite loop.
    # We can exit it with:
    #   break    → immediately stop the loop
    #   return   → exit the function entirely
    while True:

        show_menu()

        # Get user's menu choice.
        # .strip()  removes leading/trailing whitespace
        # .lower()  converts to lowercase ("H" and "h" both work)
        choice = input("  Your choice: ").strip().lower()

        # ── Handle special commands ────────────────────────────

        if choice == "0":
            print("\n  Goodbye! Good luck with your studies!\n")
            break       # 'break' exits the while loop immediately

        elif choice == "h":
            show_history()
            continue    # 'continue' jumps back to the top of the loop,
                        # skipping everything below it in this iteration

        elif choice in OPERATIONS:
            # Valid operation — run it!
            run_operation(choice)

        else:
            # User typed something unexpected
            print(f"\n  Unknown command: '{choice}'")
            print("  Enter a number 1-13, 'h' for history, or '0' to exit.\n")


# ===========================================================
# SECTION 8: PROGRAM ENTRY POINT
# ===========================================================
# This is a Python convention you'll see in almost every project.
#
# When Python runs a file directly:
#   $ python calculator.py
# the special variable __name__ is set to "__main__".
#
# When the file is imported as a module:
#   import calculator
# __name__ is set to "calculator" (the module name).
#
# So this check lets us:
#   - Run main() when we execute the file directly  ✓
#   - Skip main() when the file is imported as a module ✓
#     (so tests and other scripts can use our functions
#      without launching the whole interactive app)
#
# This is considered best practice in Python!

if __name__ == "__main__":
    main()


# ===========================================================
# APPENDIX: PYTHON OPERATORS CHEAT SHEET
# ===========================================================
#
# ARITHMETIC OPERATORS:
#   +    addition
#   -    subtraction
#   *    multiplication
#   /    division             (always returns float: 7/2 → 3.5)
#   //   floor division       (drops fraction: 7//2 → 3)
#   %    modulo / remainder   (7%3 → 1)
#   **   exponentiation       (2**8 → 256)
#
# COMPARISON OPERATORS:
#   ==   equal to
#   !=   not equal to
#   <    less than
#   >    greater than
#   <=   less than or equal to
#   >=   greater than or equal to
#
# LOGICAL OPERATORS:
#   and  both conditions must be True
#   or   at least one condition must be True
#   not  inverts True to False and vice versa
#
# USEFUL BUILT-IN FUNCTIONS:
#   print()    output text to the screen
#   input()    get text from the user (always returns a string!)
#   int()      convert to integer            int("42")   → 42
#   float()    convert to float              float("3.14") → 3.14
#   str()      convert to string             str(100)    → "100"
#   len()      length of string or list      len("hello") → 5
#   abs()      absolute value                abs(-7)     → 7
#   round()    round a number                round(3.7)  → 4
#   type()     get the type of a variable    type(3.14)  → float
#   range()    generate sequence of numbers  range(5)    → 0,1,2,3,4
#
# PYTHON DATA TYPES:
#   int     whole numbers          42, -7, 0
#   float   decimal numbers        3.14, -0.5, 1.0
#   str     text (strings)         "hello", 'world'
#   bool    True or False
#   list    ordered collection     [1, 2, 3]
#   dict    key-value pairs        {"name": "Alice", "age": 20}
#   None    represents "nothing"   (like null in other languages)
#
# ===========================================================
