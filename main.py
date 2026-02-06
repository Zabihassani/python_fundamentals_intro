#  This is a sample calculator program in python

first_number = float(input("Enter first number: "))
second_number =float(input("Enter second number: "))

operation = input("Enter operation (+, -, *, /): ")
if operation == '+':
    result = first_number + second_number
elif operation == '-':
    result = first_number - second_number
elif operation == '*':
    result = first_number * second_number
elif operation == '/':
    if second_number != 0:
        result = first_number / second_number
    else:
        result = "Error! Division by zero."
else:
    result = "Invalid operation!"       
print("The result is:", result) 



