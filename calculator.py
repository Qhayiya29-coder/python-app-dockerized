"""
Simple Calculator Application

A console-based calculator that performs basic arithmetic operations.
"""

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract two numbers"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def divide(a, b):
    """Divide two numbers"""
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

def power(a, b):
    """Raise a to the power of b"""
    return a ** b

def display_menu():
    """Display the calculator menu"""
    print("\n" + "="*40)
    print("     SIMPLE CALCULATOR")
    print("="*40)
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Exit")
    print("="*40)

def get_number(prompt):
    """Get a valid number from user"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def main():
    """Main calculator loop"""
    print("Welcome to the Simple Calculator!")
    
    while True:
        display_menu()
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '6':
            print("\nThank you for using the calculator. Goodbye!")
            break
        
        if choice not in ['1', '2', '3', '4', '5']:
            print("\nInvalid choice! Please select a valid operation.")
            continue
        
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")
        
        if choice == '1':
            result = add(num1, num2)
            operation = "+"
        elif choice == '2':
            result = subtract(num1, num2)
            operation = "-"
        elif choice == '3':
            result = multiply(num1, num2)
            operation = "*"
        elif choice == '4':
            result = divide(num1, num2)
            operation = "/"
        elif choice == '5':
            result = power(num1, num2)
            operation = "**"
        
        print(f"\nResult: {num1} {operation} {num2} = {result}")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()




