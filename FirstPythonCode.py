try:
    number = int(input("Enter a non-negative integer: "))
except ValueError:
    print("Please enter a valid integer.")
else:
    if number < 0:
        print("Factorial is only defined here for non-negative integers.")
    else:
        factorial = 1
        for value in range(1, number + 1):
            factorial *= value

        print(f"The factorial of {number} is {factorial}.")
