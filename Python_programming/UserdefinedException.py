# User-defined exception handling

# Creating our own exception class
class AgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise AgeError("Age must be 18 or above!")

    print("You are eligible.")

except AgeError as e:
    print("Error:", e)

except ValueError:
    print("Please enter a valid number.")

finally:
    print("Program completed.")