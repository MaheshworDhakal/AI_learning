# Program to demonstrate exception handling

try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    result = num1 / num2
    print("Division =", result)

except ZeroDivisionError:
    print("Error: Cannot divide a number by zero!")

except ValueError:
    print("Error: Please enter valid numbers!")

else:
    print("Division completed successfully.")

finally:
    print("Program execution completed.")