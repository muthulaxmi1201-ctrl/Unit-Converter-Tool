
def unit_converter():
    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Length Converter")
        print("2. Weight Converter")
        print("3. Temperature Converter")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n1. Meter to Kilometer")
            print("2. Kilometer to Meter")
            print("3. Meter to Centimeter")

            option = input("Choose conversion: ")
            value = float(input("Enter value: "))

            if option == "1":
                result = value / 1000
                print("Result:", result, "Kilometers")
            elif option == "2":
                result = value * 1000
                print("Result:", result, "Meters")
            elif option == "3":
                result = value * 100
                print("Result:", result, "Centimeters")
            else:
                print("Invalid option!")

        elif choice == "2":
            print("\n1. Kilogram to Gram")
            print("2. Gram to Kilogram")

            option = input("Choose conversion: ")
            value = float(input("Enter value: "))

            if option == "1":
                print("Result:", value * 1000, "Grams")
            elif option == "2":
                print("Result:", value / 1000, "Kilograms")
            else:
                print("Invalid option!")

        elif choice == "3":
            print("\n1. Celsius to Fahrenheit")
            print("2. Fahrenheit to Celsius")

            option = input("Choose conversion: ")
            value = float(input("Enter temperature: "))

            if option == "1":
                result = (value * 9/5) + 32
                print("Result:", result, "Fahrenheit")
            elif option == "2":
                result = (value - 32) * 5/9
                print("Result:", result, "Celsius")
            else:
                print("Invalid option!")

        elif choice == "4":
            print("Thank you for using Unit Converter!")
            break

        else:
            print("Invalid choice!")

try:
    unit_converter()
except ValueError:
    print("Please enter valid numeric values!")
