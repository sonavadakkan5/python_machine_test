def divide_numbers():

    try:

        a = int(input("Enter first number: "))

        b = int(input("Enter second number: "))
        
        result = a / b

        print("Result:", result)

    except ZeroDivisionError:

        print("division by zero")

    except ValueError:

        print("Error: Invalid input")

    finally:
        print("Program finished")

divide_numbers()