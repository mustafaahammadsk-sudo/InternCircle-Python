def calculator():
    print("\n--- Simple Calculator ---")
    num1 = float(input("Enter first number: "))
    op = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if op == '+':
        print(f"Result: {num1 + num2}")
    elif op == '-':
        print(f"Result: {num1 - num2}")
    elif op == '*':
        print(f"Result: {num1 * num2}")
    elif op == '/':
        if num2 != 0:
            print(f"Result: {num1 / num2}")
        else:
            print("Error: Division by zero!")
    else:
        print("Invalid operator!")

def unit_converter():
    print("\n--- Unit & Currency Converter ---")
    print("1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")
    print("3. INR to USD (Approx)")
    choice = input("Choose conversion (1/2/3): ")

    val = float(input("Enter value: "))
    if choice == '1':
        print(f"{val} km = {val * 0.621371:.2f} miles")
    elif choice == '2':
        print(f"{val}°C = {(val * 9/5) + 32:.2f}°F")
    elif choice == '3':
        print(f"₹{val} = ${val * 0.012:.2f} USD")
    else:
        print("Invalid choice!")

while True:
    print("\n=== Interactive Calculator & Unit Converter ===")
    print("1. Calculator\n2. Unit & Currency Converter\n3. Exit")
    opt = input("Select an option (1/2/3): ")
    if opt == '1':
        calculator()
    elif opt == '2':
        unit_converter()
    elif opt == '3':
        print("Goodbye!")
        break
    else:
        print("Invalid input, try again.")
