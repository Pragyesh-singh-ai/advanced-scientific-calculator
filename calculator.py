import math

history = []

def calculate():
    while True:
        print("\n===== ADVANCED SCIENTIFIC CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Percentage")
        print("8. Factorial")
        print("9. Sin")
        print("10. Cos")
        print("11. Tan")
        print("12. Log10")
        print("13. Show History")
        print("0. Exit")

        choice = input("\nChoose: ")

        try:
            if choice == "1":
                a = float(input("First number: "))
                b = float(input("Second number: "))
                result = a + b
                history.append(f"{a} + {b} = {result}")

            elif choice == "2":
                a = float(input("First number: "))
                b = float(input("Second number: "))
                result = a - b
                history.append(f"{a} - {b} = {result}")

            elif choice == "3":
                a = float(input("First number: "))
                b = float(input("Second number: "))
                result = a * b
                history.append(f"{a} × {b} = {result}")

            elif choice == "4":
                a = float(input("First number: "))
                b = float(input("Second number: "))
                result = a / b
                history.append(f"{a} ÷ {b} = {result}")

            elif choice == "5":
                a = float(input("Base: "))
                b = float(input("Exponent: "))
                result = math.pow(a, b)
                history.append(f"{a}^{b} = {result}")

            elif choice == "6":
                a = float(input("Number: "))
                result = math.sqrt(a)
                history.append(f"√{a} = {result}")

            elif choice == "7":
                a = float(input("Number: "))
                b = float(input("Percent: "))
                result = (a * b) / 100
                history.append(f"{b}% of {a} = {result}")

            elif choice == "8":
                a = int(input("Integer: "))
                result = math.factorial(a)
                history.append(f"{a}! = {result}")

            elif choice == "9":
                a = float(input("Angle (degrees): "))
                result = math.sin(math.radians(a))
                history.append(f"sin({a}) = {result}")

            elif choice == "10":
                a = float(input("Angle (degrees): "))
                result = math.cos(math.radians(a))
                history.append(f"cos({a}) = {result}")

            elif choice == "11":
                a = float(input("Angle (degrees): "))
                result = math.tan(math.radians(a))
                history.append(f"tan({a}) = {result}")

            elif choice == "12":
                a = float(input("Number: "))
                result = math.log10(a)
                history.append(f"log10({a}) = {result}")

            elif choice == "13":
                print("\n===== HISTORY =====")
                if history:
                    for item in history:
                        print(item)
                else:
                    print("No history.")

                continue

            elif choice == "0":
                print("Thank you!")
                break

            else:
                print("Invalid choice.")
                continue

            print("Result =", result)

        except Exception as e:
            print("Error:", e)

calculate()