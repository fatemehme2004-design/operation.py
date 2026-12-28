print(" addition (+)")
print(" subtraction (-)")
print(" multiplication (*)")
print(" division (/)")
print(" power (**)")

operation = input("please choose an operation: ")

num1 = float(input("please enter first number: "))
num2 = float(input("please enter second number: "))

if operation == "+":
    result = num1 + num2
    print("result:", result)

elif operation == "-":
    result = num1 - num2
    print("result:", result)

elif operation == "*":
    result = num1 * num2
    print("result:", result)

elif operation == "/":
    result = num1 / num2
    print("result:", result)

elif operation == "**":
    result = num1 ** num2
    print("result:", result)

else:
    print("invalid operation")