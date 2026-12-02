#!/usr/bin/env python3
# Created By: Sam V
# Created on: December 1st 2026
# This program converts a temperature from Celsius to Fahrenheit.


def calculate_fahrenheit():
    # GET user_Temp
    try:
        user_temp = float(input("Enter the tempature (°C): "))
    except ValueError:
        print("Please enter a valid number.")
        return

    # Calculate Temperature in Fahrenheit: 9/5 * temp in celsius + 32
    temp_fahrenheit = (9 / 5) * user_temp + 32

    # Print the result matching the test cases
    print(f"{user_temp:.1f}°C is equal to {temp_fahrenheit:.1f}°F")


# Start the program only when this file is executed directly
if __name__ == "__main__":
    calculate_fahrenheit()
